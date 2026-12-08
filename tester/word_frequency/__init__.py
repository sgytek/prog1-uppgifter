import check50
import check50.py

# The function most_common(text, n) returns a list of the n most common words as
# tuples (word, count). Words are compared in lower case, and punctuation around
# words is ignored. Words with the same count are sorted alphabetically.


@check50.check()
def exists():
    """word_frequency.py finns"""
    check50.exists("word_frequency.py")


@check50.check(exists)
def importable():
    """word_frequency.py går att importera och har funktionen most_common"""
    try:
        module = check50.py.import_("word_frequency.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som läser in text under  if __name__ == "__main__":')
    if not hasattr(module, "most_common"):
        raise check50.Failure("hittade ingen funktion som heter most_common")


def check_words(text, n, expected):
    actual = check50.py.import_("word_frequency.py").most_common(text, n)
    if actual != expected:
        raise check50.Mismatch(repr(expected), repr(actual))


@check50.check(importable)
def simple():
    """most_common("a b a c a b", 2) ger [("a", 3), ("b", 2)]"""
    check_words("a b a c a b", 2, [("a", 3), ("b", 2)])


@check50.check(importable)
def uppercase():
    """"Hello hello HELLO" räknas som samma ord"""
    check_words("Hello hello HELLO", 1, [("hello", 3)])


@check50.check(importable)
def punctuation():
    """skiljetecken runt orden ignoreras"""
    check_words("Yes, yes! No? yes.", 2, [("yes", 3), ("no", 1)])


@check50.check(importable)
def ties():
    """vid lika antal kommer orden i bokstavsordning"""
    check_words("cat dog ant dog cat", 3, [("cat", 2), ("dog", 2), ("ant", 1)])


@check50.check(importable)
def more_than_exist():
    """n större än antalet ord ger alla ord"""
    check_words("cat dog cat", 10, [("cat", 2), ("dog", 1)])
