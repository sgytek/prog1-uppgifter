import check50
import check50.py

# Funktionen is_valid(pnr) returnerar True om pnr har formen ÅÅMMDD-XXXX
# (bindestreck eller plus) och kontrollsiffran stämmer enligt Luhn-algoritmen,
# annars False. Exempelnumren är fiktiva.


@check50.check()
def finns():
    """personal_number.py finns"""
    check50.exists("personal_number.py")


@check50.check(finns)
def importerbar():
    """personal_number.py går att importera och har funktionen is_valid"""
    try:
        modul = check50.py.import_("personal_number.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som frågar efter personnummer under  if __name__ == "__main__":')
    if not hasattr(modul, "is_valid"):
        raise check50.Failure("hittade ingen funktion som heter is_valid")


def testa(pnr, svar):
    faktiskt = check50.py.import_("personal_number.py").is_valid(pnr)
    if faktiskt is not svar:
        raise check50.Failure(f'is_valid("{pnr}") gav {faktiskt!r}, väntade sig {svar}')


@check50.check(importerbar)
def giltigt_nummer():
    """"811218-9876" är giltigt"""
    testa("811218-9876", True)


@check50.check(importerbar)
def plus():
    """"121212+1212" är giltigt (plus för den som fyllt 100)"""
    testa("121212+1212", True)


@check50.check(importerbar)
def fel_kontrollsiffra():
    """"811218-9875" är ogiltigt (fel kontrollsiffra)"""
    testa("811218-9875", False)


@check50.check(importerbar)
def utan_streck():
    """"8112189876" är ogiltigt (bindestreck saknas)"""
    testa("8112189876", False)


@check50.check(importerbar)
def bokstav():
    """"81121A-9876" är ogiltigt"""
    testa("81121A-9876", False)


@check50.check(importerbar)
def for_langt():
    """"811218-98765" är ogiltigt"""
    testa("811218-98765", False)
