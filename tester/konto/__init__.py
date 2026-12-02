import check50
import check50.py

# Klassen Konto(agare) har attributen agare och saldo (börjar på 0) och metoderna
# satt_in(belopp) och ta_ut(belopp). Belopp som inte är större än 0 och uttag
# större än saldot ger ValueError. str(konto) ger "<agare>: <saldo> kr".


def nytt_konto(agare="Ada"):
    return check50.py.import_("konto.py").Konto(agare)


@check50.check()
def finns():
    """konto.py finns"""
    check50.exists("konto.py")


@check50.check(finns)
def importerbar():
    """konto.py går att importera och har klassen Konto"""
    try:
        modul = check50.py.import_("konto.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som använder klassen under  if __name__ == "__main__":')
    if not hasattr(modul, "Konto"):
        raise check50.Failure("hittade ingen klass som heter Konto")


@check50.check(importerbar)
def nytt():
    """ett nytt konto har ägare och saldot 0"""
    konto = nytt_konto("Ada")
    if konto.agare != "Ada":
        raise check50.Mismatch("Ada", repr(konto.agare))
    if konto.saldo != 0:
        raise check50.Mismatch("0", repr(konto.saldo))


@check50.check(nytt)
def insattning():
    """satt_in(100) och satt_in(50) ger saldot 150"""
    konto = nytt_konto()
    konto.satt_in(100)
    konto.satt_in(50)
    if konto.saldo != 150:
        raise check50.Mismatch("150", repr(konto.saldo))


@check50.check(insattning)
def uttag():
    """satt_in(100) och ta_ut(30) ger saldot 70"""
    konto = nytt_konto()
    konto.satt_in(100)
    konto.ta_ut(30)
    if konto.saldo != 70:
        raise check50.Mismatch("70", repr(konto.saldo))


def maste_ge_valueerror(beskrivning, gor):
    konto = nytt_konto()
    konto.satt_in(100)
    try:
        gor(konto)
    except ValueError:
        if konto.saldo != 100:
            raise check50.Failure(f"saldot ändrades till {konto.saldo} trots felet")
        return
    raise check50.Failure(f"{beskrivning} gav inget ValueError")


@check50.check(uttag)
def overtrassering():
    """ta_ut(500) med saldot 100 ger ValueError och saldot är kvar"""
    maste_ge_valueerror("ta_ut(500)", lambda k: k.ta_ut(500))


@check50.check(insattning)
def negativ_insattning():
    """satt_in(-10) ger ValueError"""
    maste_ge_valueerror("satt_in(-10)", lambda k: k.satt_in(-10))


@check50.check(uttag)
def noll_uttag():
    """ta_ut(0) ger ValueError"""
    maste_ge_valueerror("ta_ut(0)", lambda k: k.ta_ut(0))


@check50.check(insattning)
def text():
    """str(konto) ger "Ada: 150 kr\""""
    konto = nytt_konto("Ada")
    konto.satt_in(150)
    if str(konto) != "Ada: 150 kr":
        raise check50.Mismatch("Ada: 150 kr", str(konto))
