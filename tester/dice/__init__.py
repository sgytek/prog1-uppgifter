import check50
import check50.py

# Funktionen roll(count) returnerar en lista med antal slumpade heltal 1-6.
# Programmet frågar efter antal, skriver ut kasten och "Summa: <summa>".


@check50.check()
def finns():
    """dice.py finns"""
    check50.exists("dice.py")


@check50.check(finns)
def importerbar():
    """dice.py går att importera och har funktionen roll"""
    try:
        modul = check50.py.import_("dice.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som frågar efter antal under  if __name__ == "__main__":')
    if not hasattr(modul, "roll"):
        raise check50.Failure("hittade ingen funktion som heter roll")


@check50.check(importerbar)
def langd():
    """roll(5) returnerar en lista med 5 tal"""
    resultat = check50.py.import_("dice.py").roll(5)
    if not isinstance(resultat, list):
        raise check50.Failure(f"roll(5) returnerade {type(resultat).__name__}, inte en lista")
    if len(resultat) != 5:
        raise check50.Mismatch("5 tal", f"{len(resultat)} tal")


@check50.check(langd)
def intervall():
    """alla kast är heltal mellan 1 och 6"""
    kast = check50.py.import_("dice.py").roll(1000)
    fel = [k for k in kast if not isinstance(k, int) or not 1 <= k <= 6]
    if fel:
        raise check50.Failure(f"roll gav {fel[0]!r}, som inte är ett heltal mellan 1 och 6")


@check50.check(intervall)
def alla_sidor():
    """alla sidor 1-6 kommer upp (1000 kast)"""
    kast = check50.py.import_("dice.py").roll(1000)
    saknas = sorted(set(range(1, 7)) - set(kast))
    if saknas:
        raise check50.Failure(f"på 1000 kast kom aldrig {saknas[0]} upp",
                              help="Använd random.randint(1, 6).")


@check50.check(langd)
def noll():
    """roll(0) returnerar en tom lista"""
    resultat = check50.py.import_("dice.py").roll(0)
    if resultat != []:
        raise check50.Mismatch("[]", repr(resultat))


@check50.check(importerbar)
def summa():
    """programmet skriver "Summa: " och en summa mellan 3 och 18 för 3 tärningar"""
    utdata = check50.run("python3 dice.py").stdin("3", prompt=False).stdout()
    import re
    traff = re.search(r"Summa: (\d+)", utdata)
    if not traff:
        raise check50.Mismatch("Summa: <summa>", utdata)
    if not 3 <= int(traff.group(1)) <= 18:
        raise check50.Failure(f"summan {traff.group(1)} är omöjlig med 3 tärningar")
