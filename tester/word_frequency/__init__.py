import check50
import check50.py

# Funktionen most_common(text, n) returnerar en lista med de n vanligaste orden som
# tupler (ord, antal). Ord jämförs med små bokstäver, och skiljetecken runt orden
# ignoreras. Vid lika antal sorteras orden i bokstavsordning.


@check50.check()
def finns():
    """word_frequency.py finns"""
    check50.exists("word_frequency.py")


@check50.check(finns)
def importerbar():
    """word_frequency.py går att importera och har funktionen most_common"""
    try:
        modul = check50.py.import_("word_frequency.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som läser in text under  if __name__ == "__main__":')
    if not hasattr(modul, "most_common"):
        raise check50.Failure("hittade ingen funktion som heter most_common")


def testa(text, n, svar):
    faktiskt = check50.py.import_("word_frequency.py").most_common(text, n)
    if faktiskt != svar:
        raise check50.Mismatch(repr(svar), repr(faktiskt))


@check50.check(importerbar)
def enkel():
    """most_common("a b a c a b", 2) ger [("a", 3), ("b", 2)]"""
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
