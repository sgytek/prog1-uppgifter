import check50

# python students.py FIL.csv läser en CSV-fil med kolumnerna name,class,score och
# skriver ut eleverna sorterade efter poäng, högst först: "<name> (<class>): <score>".
# Saknas argument: sys.exit med "Användning: python students.py FIL". Finns inte
# filen: sys.exit med "Filen finns inte".

CSV = """name,class,score
Bo,TE1B,72
Ada,TE1A,95
Cy,TE1A,88
"""


def skriv_csv():
    with open("class.csv", "w", encoding="utf-8") as f:
        f.write(CSV)


@check50.check()
def finns():
    """students.py finns"""
    check50.exists("students.py")


@check50.check(finns)
def sorterar():
    """skriver ut eleverna i class.csv med högst poäng först"""
    skriv_csv()
    check50.run("python3 students.py class.csv") \
        .stdout(r"Ada \(TE1A\): 95\s+Cy \(TE1A\): 88\s+Bo \(TE1B\): 72",
                "Ada (TE1A): 95\nCy (TE1A): 88\nBo (TE1B): 72\n").exit(0)


@check50.check(finns)
def utan_argument():
    """utan filnamn: avslutas med felkod 1 och "Användning: python students.py FIL\""""
    check50.run("python3 students.py").stdout("Användning: python students.py FIL", regex=False).exit(1)


@check50.check(finns)
def fil_saknas():
    """fil som inte finns: avslutas med felkod 1 och "Filen finns inte\""""
    check50.run("python3 students.py missing.csv").stdout("Filen finns inte", regex=False).exit(1)
