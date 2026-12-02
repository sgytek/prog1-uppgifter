import check50
import check50.py

# Funktionen vanligaste(text, n) returnerar en lista med de n vanligaste orden som
# tupler (ord, antal). Ord jämförs med små bokstäver, och skiljetecken runt orden
# ignoreras. Vid lika antal sorteras orden i bokstavsordning.


@check50.check()
def finns():
    """ordfrekvens.py finns"""
    check50.exists("ordfrekvens.py")


@check50.check(finns)
def importerbar():
    """ordfrekvens.py går att importera och har funktionen vanligaste"""
    try:
        modul = check50.py.import_("ordfrekvens.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som läser in text under  if __name__ == "__main__":')
    if not hasattr(modul, "vanligaste"):
        raise check50.Failure("hittade ingen funktion som heter vanligaste")


def testa(text, n, svar):
    faktiskt = check50.py.import_("ordfrekvens.py").vanligaste(text, n)
    if faktiskt != svar:
        raise check50.Mismatch(repr(svar), repr(faktiskt))


@check50.check(importerbar)
def enkel():
    """vanligaste("a b a c a b", 2) ger [("a", 3), ("b", 2)]"""
    testa("a b a c a b", 2, [("a", 3), ("b", 2)])


@check50.check(importerbar)
def versaler():
    """"Hej hej HEJ" räknas som samma ord"""
    testa("Hej hej HEJ", 1, [("hej", 3)])


@check50.check(importerbar)
def skiljetecken():
    """skiljetecken runt orden ignoreras"""
    testa("Ja, ja! Nej? ja.", 2, [("ja", 3), ("nej", 1)])


@check50.check(importerbar)
def lika():
    """vid lika antal kommer orden i bokstavsordning"""
    testa("ost bil apa bil ost", 3, [("bil", 2), ("ost", 2), ("apa", 1)])


@check50.check(importerbar)
def fler_an_finns():
    """n större än antalet ord ger alla ord"""
    testa("katt hund katt", 10, [("katt", 2), ("hund", 1)])
