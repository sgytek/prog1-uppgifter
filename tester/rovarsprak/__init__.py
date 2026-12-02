import check50
import check50.py

@check50.check()
def finns():
    """rovarsprak.py finns"""
    check50.exists("rovarsprak.py")

@check50.check(finns)
def importerbar():
    """rovarsprak.py går att importera och har funktionen rovarsprak"""
    try:
        modul = check50.py.import_("rovarsprak.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som läser in text under  if __name__ == "__main__":')
    if not hasattr(modul, "rovarsprak"):
        raise check50.Failure("hittade ingen funktion som heter rovarsprak")

def testa(indata, forvantat):
    modul = check50.py.import_("rovarsprak.py")
    faktiskt = modul.rovarsprak(indata)
    if faktiskt != forvantat:
        raise check50.Mismatch(forvantat, faktiskt)

@check50.check(importerbar)
def kort():
    """rovarsprak("hej") ger "hohejoj\""""
    testa("hej", "hohejoj")

@check50.check(importerbar)
def versaler():
    """behåller versaler: "Bo" ger "BoBo\""""
    testa("Bo", "BoBo")

@check50.check(importerbar)
def mellanslag():
    """lämnar mellanslag och vokaler orörda: "ja ja" ger "joja joja\""""
    testa("ja ja", "joja joja")

@check50.check(importerbar)
def tom():
    """tom sträng ger tom sträng"""
    testa("", "")
