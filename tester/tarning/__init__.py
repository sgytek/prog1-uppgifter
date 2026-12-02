import check50
import check50.py

# Funktionen kasta(antal) returnerar en lista med antal slumpade heltal 1-6.
# Programmet frågar efter antal, skriver ut kasten och "Summa: <summa>".


@check50.check()
def finns():
    """tarning.py finns"""
    check50.exists("tarning.py")


@check50.check(finns)
def importerbar():
    """tarning.py går att importera och har funktionen kasta"""
    try:
        modul = check50.py.import_("tarning.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som frågar efter antal under  if __name__ == "__main__":')
    if not hasattr(modul, "kasta"):
        raise check50.Failure("hittade ingen funktion som heter kasta")


@check50.check(importerbar)
def langd():
    """kasta(5) returnerar en lista med 5 tal"""
    resultat = check50.py.import_("tarning.py").kasta(5)
    if not isinstance(resultat, list):
        raise check50.Failure(f"kasta(5) returnerade {type(resultat).__name__}, inte en lista")
    if len(resultat) != 5:
        raise check50.Mismatch("5 tal", f"{len(resultat)} tal")


@check50.check(langd)
def intervall():
    """alla kast är heltal mellan 1 och 6"""
    kast = check50.py.import_("tarning.py").kasta(1000)
    fel = [k for k in kast if not isinstance(k, int) or not 1 <= k <= 6]
    if fel:
        raise check50.Failure(f"kasta gav {fel[0]!r}, som inte är ett heltal mellan 1 och 6")


@check50.check(intervall)
def alla_sidor():
    """alla sidor 1-6 kommer upp (1000 kast)"""
    kast = check50.py.import_("tarning.py").kasta(1000)
    saknas = sorted(set(range(1, 7)) - set(kast))
    if saknas:
        raise check50.Failure(f"på 1000 kast kom aldrig {saknas[0]} upp",
                              help="Använd random.randint(1, 6).")


@check50.check(langd)
def noll():
    """kasta(0) returnerar en tom lista"""
    resultat = check50.py.import_("tarning.py").kasta(0)
    if resultat != []:
        raise check50.Mismatch("[]", repr(resultat))


@check50.check(importerbar)
def summa():
    """programmet skriver "Summa: " och en summa mellan 3 och 18 för 3 tärningar"""
    utdata = check50.run("python3 tarning.py").stdin("3", prompt=False).stdout()
    import re
    traff = re.search(r"Summa: (\d+)", utdata)
    if not traff:
        raise check50.Mismatch("Summa: <summa>", utdata)
    if not 3 <= int(traff.group(1)) <= 18:
        raise check50.Failure(f"summan {traff.group(1)} är omöjlig med 3 tärningar")
