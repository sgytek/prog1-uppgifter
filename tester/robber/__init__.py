import check50
import check50.py

# robber(text) returns the text in the robber language: every consonant is doubled
# with an "o" in between. Vowels (a e i o u y å ä ö) and other characters are kept.


@check50.check()
def exists():
    """robber.py finns"""
    check50.exists("robber.py")


@check50.check(exists)
def importable():
    """robber.py går att importera och har funktionen robber"""
    try:
        module = check50.py.import_("robber.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som läser in text under  if __name__ == "__main__":')
    if not hasattr(module, "robber"):
        raise check50.Failure("hittade ingen funktion som heter robber")


def check_robber(text, expected):
    actual = check50.py.import_("robber.py").robber(text)
    if actual != expected:
        raise check50.Mismatch(expected, actual)


@check50.check(importable)
def word():
    """robber("hello") ger "hohelollolo\""""
    check_robber("hello", "hohelollolo")


@check50.check(importable)
def uppercase():
    """behåller versaler: "Bo" ger "BoBo\""""
    check_robber("Bo", "BoBo")


@check50.check(importable)
def spaces():
    """lämnar mellanslag och vokaler orörda: "hi hi" ger "hohi hohi\""""
    check_robber("hi hi", "hohi hohi")


@check50.check(importable)
def empty():
    """tom sträng ger tom sträng"""
    check_robber("", "")
