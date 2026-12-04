"""Listar elevernas egna utbyggnader av uppgifterna, t.ex. lecture0/einstein/einstein_v2.py.

Testerna kör bara uppgiftens fil (einstein.py). Elever som vill göra mer bygger
vidare i en egen fil bredvid. Skriptet hittar alla sådana .py-filer i
föreläsningsmapparna, så att du kan titta på dem och ge feedback.

    python3 verktyg/hitta_utbyggnader.py                  # alla elever
    python3 verktyg/hitta_utbyggnader.py MGArts/prog1     # bara ett repo

Läser via GitHub, klonar ingenting. Kräver att gh är inloggat med lärarkontot.
Utan repon som argument används alla repon som heter prog1 där du är collaborator.
"""

import json
import re
import sys
from pathlib import Path

from uppdatera_elevrepon import elevrepon, kor

ROT = Path(__file__).resolve().parent.parent
UPPGIFTER = {p.parent.name for p in (ROT / "tester").glob("*/.cs50.yml")}
FORELASNING = re.compile(r"^lecture\d+/")


def utbyggnader(repo):
    """.py-filer i föreläsningsmapparna som inte är en uppgifts testade fil, med storlek."""
    trad = json.loads(kor("gh", "api", f"repos/{repo}/git/trees/HEAD?recursive=1"))
    filer = {f["path"]: f.get("size", 0) for f in trad.get("tree", []) if f["type"] == "blob"}
    hittade = []
    for sokvag, storlek in sorted(filer.items()):
        if not FORELASNING.match(sokvag) or not sokvag.endswith(".py"):
            continue
        delar = sokvag.split("/")
        # lecture0/einstein/einstein.py är uppgiften själv, den testas.
        if len(delar) == 3 and delar[1] in UPPGIFTER and delar[2] == f"{delar[1]}.py":
            continue
        uppgift = delar[1] if len(delar) == 3 and delar[1] in UPPGIFTER else None
        original = filer.get(f"{delar[0]}/{uppgift}/{uppgift}.py") if uppgift else None
        hittade.append((sokvag, storlek, original))
    return hittade


def main():
    repon = sys.argv[1:] or elevrepon()
    if not repon:
        sys.exit("Hittade inga elevrepon. Har du accepterat elevernas inbjudningar?")
    totalt = 0
    for repo in repon:
        try:
            hittade = utbyggnader(repo)
        except RuntimeError as e:
            print(f"{repo}: FEL\n    {e}")
            continue
        if not hittade:
            continue
        totalt += len(hittade)
        print(f"{repo}  ({len(hittade)} st)")
        for sokvag, storlek, original in hittade:
            jamfor = f", uppgiftens fil {original} byte" if original is not None else ""
            print(f"    {sokvag}  ({storlek} byte{jamfor})")
            print(f"      https://github.com/{repo}/blob/HEAD/{sokvag}")
    print(f"\n{totalt} utbyggnader i {len(repon)} repon.")


if __name__ == "__main__":
    main()
