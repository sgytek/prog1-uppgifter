import re
import sys
from pathlib import Path

import check50
import check50.py

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# The function roll(count) returns a list of count random integers 1-6.
# The program asks for a count, prints the rolls and "Sum: <sum>".


@check50.check()
def exists():
    """dice.py finns"""
    check50.exists("dice.py")


@check50.check(exists)
def importable():
    """dice.py går att importera och har funktionen roll"""
    try:
        module = check50.py.import_("dice.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som frågar efter antal under  if __name__ == "__main__":')
    if not hasattr(module, "roll"):
        raise check50.Failure("hittade ingen funktion som heter roll")


@check50.check(importable)
def length():
    """roll(5) returnerar en lista med 5 tal"""
    result = check50.py.import_("dice.py").roll(5)
    if not isinstance(result, list):
        raise check50.Failure(f"roll(5) returnerade {type(result).__name__}, inte en lista")
    if len(result) != 5:
        raise check50.Mismatch("5 tal", f"{len(result)} tal")


@check50.check(length)
def value_range():
    """alla kast är heltal mellan 1 och 6"""
    rolls = check50.py.import_("dice.py").roll(1000)
    wrong = [r for r in rolls if not isinstance(r, int) or not 1 <= r <= 6]
    if wrong:
        raise check50.Failure(f"roll gav {wrong[0]!r}, som inte är ett heltal mellan 1 och 6")


@check50.check(value_range)
def all_sides():
    """alla sidor 1-6 kommer upp (1000 kast)"""
    rolls = check50.py.import_("dice.py").roll(1000)
    missing = sorted(set(range(1, 7)) - set(rolls))
    if missing:
        raise check50.Failure(f"på 1000 kast kom aldrig {missing[0]} upp",
                              help="Använd random.randint(1, 6).")


@check50.check(length)
def zero():
    """roll(0) returnerar en tom lista"""
    result = check50.py.import_("dice.py").roll(0)
    if result != []:
        raise check50.Mismatch("[]", repr(result))


@check50.check(importable)
def total():
    """3 tärningar ger "Sum: " och en summa mellan 3 och 18"""
    run = Run("python3 dice.py", ["3"])
    match = re.search(r"(?:Sum|Summa): (\d+)", run.output)  # Summa: Swedish, before 2026-12-08
    if not match:
        raise run.mismatch("Sum: <sum>")
    if not 3 <= int(match.group(1)) <= 18:
        raise run.failure(f"summan {match.group(1)} är omöjlig med 3 tärningar")
    run.expect_exit(0)
