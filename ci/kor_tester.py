"""Kör check50 på en elevs repo. Används av GitHub Actions i elevernas repon.

    python kor_tester.py UPPGIFTSREPO ELEVREPO

UPPGIFTSREPO är en klon av det här repot (prog1-uppgifter). ELEVREPO är
elevens repo. Varje mapp i elevens repo som har samma namn som en uppgift
i tester/ här (en mapp med .cs50.yml) testas mot den uppgiftens tester.
Mappen kan ligga i en föreläsningsmapp (lecture0/hello) eller direkt i repot (hello).

Skriver resultatet i loggen och, i GitHub Actions, som en tabell i
körningens sammanfattning. Avslutar med kod 1 om något test inte går igenom.
"""

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

GRON, ROD, GUL, NOLL = "\033[32m", "\033[31m", "\033[33m", "\033[0m"


OVERSATTNINGAR = [
    (r"(.+) not found", r"hittade inte filen \1. Kolla att den heter exakt så, med små bokstäver, "
                        r"och ligger i uppgiftens mapp."),
    (r"expected program to reject input, but it did not",
     "programmet godtog svaret, men det skulle ha frågat igen"),
    (r"expected exit code (\d+), not (\d+)", r"programmet skulle avslutas med kod \1, men avslutades med kod \2"),
    (r"timed out while waiting for program to exit",
     "programmet avslutades inte. Väntar det kanske på mer inmatning?"),
    (r"expected prompt for input, found none", "programmet frågade inte efter inmatning"),
]


def oversatt(text):
    """Översätter check50:s vanligaste engelska felmeddelanden till svenska."""
    for monster, svenska in OVERSATTNINGAR:
        if re.fullmatch(monster, text):
            return re.sub(monster, svenska, text)
    return text


def visa(varde):
    """Gör ett förväntat eller faktiskt värde läsbart: utan avslutande radbrytning, fler rader indragna."""
    text = str(varde).rstrip("\n")
    return text.replace("\n", "\n" + " " * 18) if text else "(ingenting)"


def visa_indata(rad):
    """En rad som testet skrev in, så att mellanslag och tomma rader syns."""
    if rad == "":
        return "(tom rad)"
    return f'"{rad}"' if rad != rad.strip() else rad


def beskriv_korning(orsak_data, orsak):
    """Rader som visar en körning som i terminalen: kommandot, indata, vad som väntades och vad som hände.

    Testerna lägger till command, input och run med hjälpen tester/_terminal.py.
    """
    rader = []
    kommando = orsak_data.get("command", "")
    indata = orsak_data.get("input") or []
    if len(kommando.split()) > 2 or not indata:
        rader.append("testet körde:     " + re.sub(r"^python3 ", "python ", kommando))
    if indata:
        rader.append("testet skrev in:  " + ", sedan ".join(visa_indata(r) for r in indata))
    if orsak_data.get("expected") is not None:
        rader.append("väntade sig:      " + visa(orsak_data["expected"]))
    elif orsak:
        rader.append(orsak)
    rader.append("så här blev det:  " + visa(orsak_data["run"]))
    return rader


def kor_uppgift(uppgift_dir, elev_dir):
    """Kör check50 för en uppgift. Returnerar en lista med resultat, eller None vid krasch."""
    with tempfile.TemporaryDirectory() as tmp:
        utfil = Path(tmp) / "resultat.json"
        subprocess.run(
            ["check50", "--dev", str(uppgift_dir), "-o", "json", "--output-file", str(utfil)],
            cwd=elev_dir,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        try:
            return json.loads(utfil.read_text(encoding="utf-8"))["results"]
        except (OSError, ValueError, KeyError, TypeError):
            return None


def installera_beroenden(uppgiftsmappar):
    """Installerar paket som uppgifterna listar under dependencies i .cs50.yml, t.ex. pytest.

    check50 --dev hoppar över det steget, så skriptet gör det i stället.
    """
    import yaml

    paket = set()
    for mapp in uppgiftsmappar:
        installningar = yaml.safe_load((mapp / ".cs50.yml").read_text(encoding="utf-8")) or {}
        paket.update((installningar.get("check50") or {}).get("dependencies") or [])
    if paket:
        print("Installerar " + ", ".join(sorted(paket)))
        subprocess.run([sys.executable, "-m", "pip", "install", "--quiet", *sorted(paket)])


def hitta_uppgiftsmappar(elevrepo, uppgifter):
    """Uppgiftsmappar i elevens repo, som (visningsnamn, uppgift, sökväg).

    Letar i föreläsningsmapparna (lecture0/hello) och direkt i repot (hello).
    """
    hittade = []
    for uppgift in uppgifter:
        kandidater = [elevrepo / uppgift] + sorted(elevrepo.glob(f"*/{uppgift}"))
        for mapp in kandidater:
            if mapp.is_dir() and not any(led.startswith(".") for led in mapp.relative_to(elevrepo).parts):
                hittade.append((mapp.relative_to(elevrepo).as_posix(), uppgift, mapp))
    return sorted(hittade)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    uppgiftsrepo, elevrepo = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()

    uppgifter = sorted(p.parent.name for p in uppgiftsrepo.glob("tester/*/.cs50.yml"))
    hittade = hitta_uppgiftsmappar(elevrepo, uppgifter)

    sammanfattning = ["## Testresultat", ""]
    alla_ok = True

    if not hittade:
        print("Hittade inga uppgiftsmappar att testa.")
        print("Mapparna måste ligga i en föreläsningsmapp, t.ex. lecture0/hello, "
              "och heta exakt som uppgifterna: " + ", ".join(uppgifter))
        sammanfattning.append("Inga uppgiftsmappar hittades. Mapparna måste ligga i en föreläsningsmapp, "
                              "t.ex. `lecture0/hello`, och heta exakt som uppgifterna.")

    installera_beroenden({uppgiftsrepo / "tester" / u for _, u, _ in hittade})

    for namn, uppgift, mapp in hittade:
        print(f"\n===== {namn} =====")
        resultat = kor_uppgift(uppgiftsrepo / "tester" / uppgift, mapp)
        if resultat is None:
            alla_ok = False
            print(f"{ROD}:( Testerna kunde inte köras.{NOLL}")
            sammanfattning += [f"### ❌ {namn}", "", "Testerna kunde inte köras.", ""]
            continue

        godkanda = sum(1 for r in resultat if r["passed"] is True)
        ikon = "✅" if godkanda == len(resultat) else "❌"
        alla_ok = alla_ok and godkanda == len(resultat)
        sammanfattning += [f"### {ikon} {namn} ({godkanda}/{len(resultat)})", ""]

        for r in resultat:
            if r["passed"] is True:
                print(f"{GRON}:) {r['description']}{NOLL}")
                sammanfattning.append(f"- ✅ {r['description']}")
            elif r["passed"] is False:
                orsak_data = r.get("cause") or {}
                orsak = oversatt(orsak_data.get("rationale") or "")
                print(f"{ROD}:( {r['description']}{NOLL}")
                sammanfattning.append(f"- ❌ {r['description']}")
                if "run" in orsak_data:
                    jamforelse = beskriv_korning(orsak_data, orsak)
                elif orsak_data.get("expected") is not None and orsak_data.get("actual") is not None:
                    jamforelse = [
                        "väntade sig:      " + visa(orsak_data["expected"]),
                        "fick:             " + visa(orsak_data["actual"]),
                    ]
                elif orsak:
                    jamforelse = [orsak]
                else:
                    jamforelse = []
                if orsak_data.get("help"):
                    jamforelse.append(orsak_data["help"])
                rader = [r for rad in jamforelse for r in rad.splitlines()]
                for rad in rader:
                    print(f"    {rad}")
                if rader:
                    sammanfattning += ["  ```"] + [f"  {r}" for r in rader] + ["  ```"]
            else:
                print(f"{GUL}:| {r['description']}{NOLL}")
                print("    kördes inte, eftersom ett tidigare test misslyckades")
                sammanfattning.append(f"- ⏸️ {r['description']} (kördes inte)")
        sammanfattning.append("")

    print()
    print(f"{GRON}Alla tester gick igenom!{NOLL}" if alla_ok else f"{ROD}Något test gick inte igenom. Se ovan.{NOLL}")

    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("\n".join(sammanfattning) + "\n")

    sys.exit(0 if alla_ok else 1)


if __name__ == "__main__":
    main()
