import check50

# Hälsar på varje namn som ges som kommandoradsargument, ett per rad: "Hej, <namn>!".
# Utan argument: avslutar med sys.exit och ett meddelande som börjar med "Användning".


@check50.check()
def finns():
    """greet.py finns"""
    check50.exists("greet.py")


@check50.check(finns)
def ett_namn():
    """python greet.py Ada ger "Hej, Ada!\""""
    check50.run("python3 greet.py Ada").stdout("Hej, Ada!", regex=False).exit(0)


@check50.check(finns)
def flera_namn():
    """python greet.py Ada Bo Cy hälsar på alla tre"""
    check50.run("python3 greet.py Ada Bo Cy") \
        .stdout("Hej, Ada!", regex=False).stdout("Hej, Bo!", regex=False) \
        .stdout("Hej, Cy!", regex=False).exit(0)


@check50.check(finns)
def inga_argument():
    """utan namn: avslutas med felkod 1 och ett meddelande som börjar med "Användning\""""
    check50.run("python3 greet.py").stdout("Användning", regex=False).exit(1)
