import check50

# python elever.py FIL.csv läser en CSV-fil med kolumnerna namn,klass,poang och
# skriver ut eleverna sorterade efter poäng, högst först: "<namn> (<klass>): <poang>".
# Saknas argument: sys.exit med "Användning: python elever.py FIL". Finns inte
# filen: sys.exit med "Filen finns inte".

CSV = """namn,klass,poang
Bo,TE1B,72
Ada,TE1A,95
Cy,TE1A,88
"""


def skriv_csv():
    with open("klass.csv", "w", encoding="utf-8") as f:
        f.write(CSV)


@check50.check()
def finns():
    """elever.py finns"""
    check50.exists("elever.py")


@check50.check(finns)
def sorterar():
    """skriver ut eleverna i klass.csv med högst poäng först"""
    skriv_csv()
    check50.run("python3 elever.py klass.csv") \
        .stdout(r"Ada \(TE1A\): 95\s+Cy \(TE1A\): 88\s+Bo \(TE1B\): 72",
                "Ada (TE1A): 95\nCy (TE1A): 88\nBo (TE1B): 72\n").exit(0)


@check50.check(finns)
def utan_argument():
    """utan filnamn: avslutas med felkod 1 och "Användning: python elever.py FIL\""""
    check50.run("python3 elever.py").stdout("Användning: python elever.py FIL", regex=False).exit(1)


@check50.check(finns)
def fil_saknas():
    """fil som inte finns: avslutas med felkod 1 och "Filen finns inte\""""
    check50.run("python3 elever.py finnsinte.csv").stdout("Filen finns inte", regex=False).exit(1)
