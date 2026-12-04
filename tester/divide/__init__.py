import check50

# Läser täljare och nämnare (heltal, ett per rad) och skriver kvoten med två decimaler.
# Nämnaren 0 ger "Det går inte att dela med noll". Något som inte är ett heltal
# ger "Det där är inget heltal". Programmet avslutas normalt i alla fallen.


def dela(taljare, namnare, svar):
    check50.run("python3 divide.py") \
        .stdin(taljare, prompt=False).stdin(namnare, prompt=False) \
        .stdout(rf"(?<![\d.]){svar.replace('.', r'\.')}(?![\d])", svar + "\n").exit(0)


@check50.check()
def finns():
    """divide.py finns"""
    check50.exists("divide.py")


@check50.check(finns)
def jamn():
    """7 delat med 2 ger 3.50"""
    dela("7", "2", "3.50")


@check50.check(finns)
def avrundning():
    """10 delat med 3 ger 3.33"""
    dela("10", "3", "3.33")


@check50.check(finns)
def negativ():
    """-9 delat med 4 ger -2.25"""
    dela("-9", "4", "-2.25")


@check50.check(finns)
def noll():
    """1 delat med 0 ger "Det går inte att dela med noll\""""
    check50.run("python3 divide.py").stdin("1", prompt=False).stdin("0", prompt=False) \
        .stdout("Det går inte att dela med noll").exit(0)


@check50.check(finns)
def inte_heltal():
    """3 och sedan "två" ger "Det där är inget heltal\""""
    check50.run("python3 divide.py").stdin("3", prompt=False).stdin("två", prompt=False) \
        .stdout("Det där är inget heltal").exit(0)
