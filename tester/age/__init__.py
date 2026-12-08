import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Asks for an age until the user types an integer that is 0 or larger.
# Then prints "In 10 years you will be <age + 10> years old."


def check_answer(inputs, age):
    expected = f"In 10 years you will be {age + 10} years old."
    swedish = f"Om 10 år är du {age + 10} år."
    Run("python3 age.py", inputs) \
        .expect_output(expected, expected, regex=False, swedish=swedish).expect_exit(0)


def check_asks_again(text, help):
    Run("python3 age.py", [text]).expect_waiting(help=help)


@check50.check()
def exists():
    """age.py finns"""
    check50.exists("age.py")


@check50.check(exists)
def integer():
    """15 ger "In 10 years you will be 25 years old.\""""
    check_answer(["15"], 15)


@check50.check(exists)
def text_rejected():
    """frågar igen när man skriver fifteen"""
    check_asks_again("fifteen", help="Tips: try/except ValueError och en while-loop.")


@check50.check(text_rejected)
def text_then_integer():
    """fifteen och sedan 15 ger "In 10 years you will be 25 years old.\""""
    check_answer(["fifteen", "15"], 15)


@check50.check(exists)
def negative_rejected():
    """frågar igen när man skriver -3"""
    check_asks_again("-3", help="En ålder kan inte vara negativ. Fråga igen om talet är mindre än 0.")


@check50.check(exists)
def decimal_rejected():
    """frågar igen när man skriver 15.5"""
    check_asks_again("15.5", help="Åldern ska vara ett heltal. int() ger ValueError för 15.5.")


@check50.check(exists)
def zero():
    """0 är en giltig ålder och ger "In 10 years you will be 10 years old.\""""
    check_answer(["0"], 0)
