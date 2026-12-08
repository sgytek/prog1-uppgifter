import check50
import check50.py

# The function is_valid(number) returns True if number has the form YYMMDD-XXXX
# (hyphen or plus) and the check digit is correct according to the Luhn algorithm,
# otherwise False. The example numbers are fictional.


@check50.check()
def exists():
    """personal_number.py finns"""
    check50.exists("personal_number.py")


@check50.check(exists)
def importable():
    """personal_number.py går att importera och har funktionen is_valid"""
    try:
        module = check50.py.import_("personal_number.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som frågar efter personnummer under  if __name__ == "__main__":')
    if not hasattr(module, "is_valid"):
        raise check50.Failure("hittade ingen funktion som heter is_valid")


def check_number(number, expected):
    actual = check50.py.import_("personal_number.py").is_valid(number)
    if actual is not expected:
        raise check50.Failure(f'is_valid("{number}") gav {actual!r}, väntade sig {expected}')


@check50.check(importable)
def valid_number():
    """"811218-9876" är giltigt"""
    check_number("811218-9876", True)


@check50.check(importable)
def plus():
    """"121212+1212" är giltigt (plus för den som fyllt 100)"""
    check_number("121212+1212", True)


@check50.check(importable)
def wrong_check_digit():
    """"811218-9875" är ogiltigt (fel kontrollsiffra)"""
    check_number("811218-9875", False)


@check50.check(importable)
def no_hyphen():
    """"8112189876" är ogiltigt (bindestreck saknas)"""
    check_number("8112189876", False)


@check50.check(importable)
def letter():
    """"81121A-9876" är ogiltigt"""
    check_number("81121A-9876", False)


@check50.check(importable)
def too_long():
    """"811218-98765" är ogiltigt"""
    check_number("811218-98765", False)
