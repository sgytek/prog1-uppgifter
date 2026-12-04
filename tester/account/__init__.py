import check50
import check50.py

# Klassen Account(owner) har attributen owner och balance (börjar på 0) och
# metoderna deposit(amount) och withdraw(amount). Belopp som inte är större än 0
# och uttag större än saldot ger ValueError. str(account) ger "<owner>: <balance> kr".


def nytt_konto(owner="Ada"):
    return check50.py.import_("account.py").Account(owner)


@check50.check()
def finns():
    """account.py finns"""
    check50.exists("account.py")


@check50.check(finns)
def importerbar():
    """account.py går att importera och har klassen Account"""
    try:
        modul = check50.py.import_("account.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som använder klassen under  if __name__ == "__main__":')
    if not hasattr(modul, "Account"):
        raise check50.Failure("hittade ingen klass som heter Account")


@check50.check(importerbar)
def nytt():
    """ett nytt konto har owner och balance 0"""
    konto = nytt_konto("Ada")
    if konto.owner != "Ada":
        raise check50.Mismatch("Ada", repr(konto.owner))
    if konto.balance != 0:
        raise check50.Mismatch("0", repr(konto.balance))


@check50.check(nytt)
def insattning():
    """deposit(100) och deposit(50) ger balance 150"""
    konto = nytt_konto()
    konto.deposit(100)
    konto.deposit(50)
    if konto.balance != 150:
        raise check50.Mismatch("150", repr(konto.balance))


@check50.check(insattning)
def uttag():
    """deposit(100) och withdraw(30) ger balance 70"""
    konto = nytt_konto()
    konto.deposit(100)
    konto.withdraw(30)
    if konto.balance != 70:
        raise check50.Mismatch("70", repr(konto.balance))


def maste_ge_valueerror(beskrivning, gor):
    konto = nytt_konto()
    konto.deposit(100)
    try:
        gor(konto)
    except ValueError:
        if konto.balance != 100:
            raise check50.Failure(f"balance ändrades till {konto.balance} trots felet")
        return
    raise check50.Failure(f"{beskrivning} gav inget ValueError")


@check50.check(uttag)
def overtrassering():
    """withdraw(500) med balance 100 ger ValueError och balance är kvar"""
    maste_ge_valueerror("withdraw(500)", lambda k: k.withdraw(500))


@check50.check(insattning)
def negativ_insattning():
    """deposit(-10) ger ValueError"""
    maste_ge_valueerror("deposit(-10)", lambda k: k.deposit(-10))


@check50.check(uttag)
def noll_uttag():
    """withdraw(0) ger ValueError"""
    maste_ge_valueerror("withdraw(0)", lambda k: k.withdraw(0))


@check50.check(insattning)
def text():
    """str(account) ger "Ada: 150 kr\""""
    konto = nytt_konto("Ada")
    konto.deposit(150)
    if str(konto) != "Ada: 150 kr":
        raise check50.Mismatch("Ada: 150 kr", str(konto))
