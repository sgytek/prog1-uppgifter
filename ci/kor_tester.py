"""Kör check50 på en elevs repo. Används av GitHub Actions i elevernas repon.

    python kor_tester.py UPPGIFTSREPO ELEVREPO

UPPGIFTSREPO är en klon av det här repot (prog1-uppgifter). ELEVREPO är
elevens repo. Varje mapp i elevens repo som har samma namn som en uppgift
i tester/ här (en mapp med .cs50.yml) testas mot den uppgiftens tester.

Skriver resultatet i loggen och, i GitHub Actions, som en tabell i
körningens sammanfattning. Avslutar med kod 1 om något test inte går igenom.
"""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

GRON, ROD, GUL, NOLL = "\033[32m", "\033[31m", "\033[33m", "\033[0m"


def visa(varde):
    """Gör ett förväntat eller faktiskt värde läsbart: utan avslutande radbrytning, fler rader indragna."""
    text = str(varde).rstrip("\n")
    return text.replace("\n", "\n             ") if text else "(ingenting)"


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


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    uppgiftsrepo, elevrepo = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()

    uppgifter = sorted(p.parent.name for p in uppgiftsrepo.glob("tester/*/.cs50.yml"))
    hittade = [u for u in uppgifter if (elevrepo / u).is_dir()]

    sammanfattning = ["## Testresultat", ""]
    alla_ok = True
    visade_jamforelse = False

    if not hittade:
        print("Hittade inga uppgiftsmappar att testa.")
        print("Mapparna måste heta exakt som uppgifterna: " + ", ".join(uppgifter))
        sammanfattning.append("Inga uppgiftsmappar hittades. Mapparna måste heta exakt som uppgifterna.")

    for uppgift in hittade:
        print(f"\n===== {uppgift} =====")
        resultat = kor_uppgift(uppgiftsrepo / "tester" / uppgift, elevrepo / uppgift)
        if resultat is None:
            alla_ok = False
            print(f"{ROD}:( Testerna kunde inte köras.{NOLL}")
            sammanfattning += [f"### ❌ {uppgift}", "", "Testerna kunde inte köras.", ""]
            continue

        godkanda = sum(1 for r in resultat if r["passed"] is True)
        ikon = "✅" if godkanda == len(resultat) else "❌"
        alla_ok = alla_ok and godkanda == len(resultat)
        sammanfattning += [f"### {ikon} {uppgift} ({godkanda}/{len(resultat)})", ""]

        for r in resultat:
            if r["passed"] is True:
                print(f"{GRON}:) {r['description']}{NOLL}")
                sammanfattning.append(f"- ✅ {r['description']}")
            elif r["passed"] is False:
                orsak_data = r.get("cause") or {}
                orsak = orsak_data.get("rationale") or ""
                print(f"{ROD}:( {r['description']}{NOLL}")
                sammanfattning.append(f"- ❌ {r['description']}")
                if orsak_data.get("expected") is not None and orsak_data.get("actual") is not None:
                    jamforelse = [
                        "väntade sig: " + visa(orsak_data["expected"]),
                        "fick:        " + visa(orsak_data["actual"]),
                    ]
                    visade_jamforelse = True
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

    if visade_jamforelse:
        tips = ("Det testet skrev in när ditt program frågade syns inte under \"fick\". "
                "Därför kan frågan och svaret hamna på samma rad.")
        print(f"\n{tips}")
        sammanfattning += [f"*{tips}*", ""]

    print()
    print(f"{GRON}Alla tester gick igenom!{NOLL}" if alla_ok else f"{ROD}Något test gick inte igenom. Se ovan.{NOLL}")

    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("\n".join(sammanfattning) + "\n")

    sys.exit(0 if alla_ok else 1)


if __name__ == "__main__":
    main()
