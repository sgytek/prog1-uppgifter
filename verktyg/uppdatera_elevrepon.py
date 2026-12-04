"""Skickar ändringar i mallen (sgytek/prog1-mall) till elevernas repon som pull requests.

Ett elevrepo är en kopia av mallen från när det skapades. Ändringar i mallen
kommer inte dit av sig själva. Skriptet kopierar de filer som mallen äger
(se MALLENS_FILER) till en ny gren i varje elevrepo och öppnar en pull request.
Eleven mergar den, precis som efter en granskning.

    python3 verktyg/uppdatera_elevrepon.py                 # visa vad som skulle hända
    python3 verktyg/uppdatera_elevrepon.py --skicka        # skicka till alla elever
    python3 verktyg/uppdatera_elevrepon.py --skicka MGArts/prog1   # bara ett repo

Utan repon som argument hittar skriptet alla repon som heter prog1 där du är
collaborator, alltså alla elever vars inbjudan du har accepterat. Kräver att
gh är inloggat med lärarkontot.

Elevens egna filer (uppgifter, projekt, README) rörs aldrig.

Kursfilen kurs/README.md byggs från README.md här (se bygg_kursfil.py), så
ändrade uppgiftstexter når eleverna nästa gång skriptet körs.

Skriptet städar också: grenar som det har skapat tidigare (mall-…) och vars
pull request redan är mergad tas bort från GitHub. Elevens egna grenar rörs inte.
"""

import argparse
import datetime
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from bygg_kursfil import STANDARD_UT, bygg_kursfil

MALL = "sgytek/prog1-mall"
REPONAMN = "prog1"
# Sökvägar i mallen som läraren äger och som skrivs över i elevernas repon.
MALLENS_FILER = [".github", ".vscode", "notes", "kurs"]
# Startfiler som bara läggs till om eleven inte redan har dem. Eleven skriver i dem.
STARTFILER = ["scratch.py"]
# Filer där mallens rader läggs till om de saknas. Elevens egna rader behålls.
RADFILER = [".gitignore"]


def kor(*kommando, cwd=None, fanga=True):
    resultat = subprocess.run(kommando, cwd=cwd, text=True, capture_output=fanga)
    if resultat.returncode != 0:
        raise RuntimeError(f"{' '.join(kommando)} misslyckades:\n{resultat.stderr.strip()}")
    return resultat.stdout.strip() if fanga else ""


def elevrepon():
    """Alla repon med namnet prog1 där lärarkontot är collaborator (men inte ägare)."""
    jag = kor("gh", "api", "user", "--jq", ".login")
    sidor = kor("gh", "api", "--paginate", "user/repos?affiliation=collaborator&per_page=100",
                "--jq", ".[] | {namn: .full_name, ager: .owner.login, kort: .name}")
    repon = [json.loads(rad) for rad in sidor.splitlines() if rad]
    return sorted(r["namn"] for r in repon if r["kort"] == REPONAMN and r["ager"] != jag)


def kopiera_mallens_filer(mall_dir, elev_dir):
    for sokvag in STARTFILER:
        if (mall_dir / sokvag).exists() and not (elev_dir / sokvag).exists():
            shutil.copy2(mall_dir / sokvag, elev_dir / sokvag)
    for sokvag in RADFILER:
        kalla, mal = mall_dir / sokvag, elev_dir / sokvag
        if not kalla.exists():
            continue
        befintliga = mal.read_text(encoding="utf-8").splitlines() if mal.exists() else []
        saknas = [r for r in kalla.read_text(encoding="utf-8").splitlines() if r.strip() and r not in befintliga]
        if saknas:
            mal.write_text("\n".join(befintliga + saknas) + "\n", encoding="utf-8", newline="\n")
    for sokvag in MALLENS_FILER:
        kalla, mal = mall_dir / sokvag, elev_dir / sokvag
        if kalla.is_dir():
            # Behåll filer som eleven har lagt till själv, skriv bara över mallens.
            shutil.copytree(kalla, mal, dirs_exist_ok=True)
        elif kalla.exists():
            mal.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(kalla, mal)


def stada(repo, skicka):
    """Tar bort skriptets egna grenar (mall-…) vars pull request redan är mergad."""
    grenar = kor("gh", "api", "--paginate", f"repos/{repo}/branches", "--jq", ".[].name").splitlines()
    borttagna = []
    for gren in (g for g in grenar if g.startswith("mall-")):
        mergad = kor("gh", "pr", "list", "--repo", repo, "--head", gren, "--state", "merged",
                     "--json", "number", "--jq", "length")
        if mergad != "0":
            if skicka:
                kor("gh", "api", "-X", "DELETE", f"repos/{repo}/git/refs/heads/{gren}")
            borttagna.append(gren)
    if not borttagna:
        return ""
    return ("tog bort " if skicka else "skulle ta bort ") + "mergade grenar: " + ", ".join(borttagna)


def uppdatera(repo, mall_dir, gren, skicka, tmp):
    elev_dir = tmp / repo.replace("/", "__")
    kor("gh", "repo", "clone", repo, str(elev_dir), "--", "--quiet", "--depth", "1")
    standardgren = kor("git", "branch", "--show-current", cwd=elev_dir)
    kopiera_mallens_filer(mall_dir, elev_dir)
    andringar = kor("git", "status", "--porcelain", "--", *MALLENS_FILER, *STARTFILER, *RADFILER, cwd=elev_dir)
    if not andringar:
        return "redan uppdaterat"
    if not skicka:
        return "skulle få en pull request:\n      " + andringar.replace("\n", "\n      ")

    kor("git", "switch", "--quiet", "-c", gren, cwd=elev_dir)
    kor("git", "add", "--", *MALLENS_FILER, *STARTFILER, *RADFILER, cwd=elev_dir)
    kor("git", "commit", "--quiet", "-m", "Uppdatering från läraren", cwd=elev_dir)
    kor("git", "push", "--quiet", "-u", "origin", gren, cwd=elev_dir)
    url = kor("gh", "pr", "create", "--repo", repo, "--base", standardgren, "--head", gren,
              "--title", "Uppdatering från läraren",
              "--body", (
                  "Läraren har uppdaterat kursens filer (instruktioner till Copilot, "
                  "anteckningar och uppgiftstexter). Dina egna filer ändras inte.\n\n"
                  "**Gör så här:**\n\n"
                  "1. Klicka **Merge pull request → Confirm merge** här nedanför.\n"
                  "2. I GitHub Desktop: välj `main` under **Current branch**, "
                  "klicka **Fetch origin** och sedan **Pull origin**.\n"
                  "3. Arbetar du i en projektgren just nu, till exempel `project2`? Välj den under "
                  "**Current branch** och klicka på menyn **Branch → Update from main**. "
                  "Klicka sedan **Push origin**. Då får grenen också uppdateringen.\n\n"
                  "Nya grenar du skapar från `main` får uppdateringen automatiskt."),
              cwd=elev_dir)
    return f"pull request: {url}"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repon", nargs="*", help="elevrepon, t.ex. MGArts/prog1 (standard: alla)")
    parser.add_argument("--skicka", action="store_true", help="skapa grenar och pull requests på riktigt")
    args = parser.parse_args()

    repon = args.repon or elevrepon()
    if not repon:
        sys.exit("Hittade inga elevrepon. Har du accepterat elevernas inbjudningar?")
    gren = "mall-" + datetime.datetime.now().strftime("%Y%m%d-%H%M")
    print(("Skickar till" if args.skicka else "Provkörning (lägg till --skicka för att skicka),")
          + f" {len(repon)} repon. Filer från mallen: {', '.join(MALLENS_FILER + STARTFILER + RADFILER)}\n")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        mall_dir = tmp / "mall"
        kor("gh", "repo", "clone", MALL, str(mall_dir), "--", "--quiet", "--depth", "1")
        # Uppgiftstexterna tas från det här repot, så att eleverna får den senaste versionen
        # även om mallrepot inte har pushats sedan README ändrades.
        bygg_kursfil(mall_dir / STANDARD_UT.relative_to(STANDARD_UT.parents[1]))
        fel = 0
        for repo in repon:
            try:
                print(f"  {repo}: {uppdatera(repo, mall_dir, gren, args.skicka, tmp)}")
                stadning = stada(repo, args.skicka)
                if stadning:
                    print(f"      {stadning}")
            except RuntimeError as e:
                fel += 1
                print(f"  {repo}: FEL\n      {e}")
    sys.exit(1 if fel else 0)


if __name__ == "__main__":
    main()
