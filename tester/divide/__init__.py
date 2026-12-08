import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Reads a numerator and a denominator (integers, one per line) and prints the
# quotient with two decimals. A denominator of 0 gives "Cannot divide by zero".
# Anything that is not an integer gives "That is not an integer". The program
# exits normally in every case.


SWEDISH = {"Cannot divide by zero": "Det går inte att dela med noll",
           "That is not an integer": "Det där är inget heltal"}


def check_quotient(numerator, denominator, expected, help=None):
    Run("python3 divide.py", [numerator, denominator]) \
        .expect_output(rf"(?<![\d.]){expected.replace('.', r'\.')}(?![\d])", expected, help=help,
                       swedish=SWEDISH.get(expected)) \
        .expect_exit(0)


@check50.check()
def exists():
    """divide.py finns"""
    check50.exists("divide.py")


@check50.check(exists)
def even():
    """7 delat med 2 ger 3.50"""
    check_quotient("7", "2", "3.50", help='Två decimaler: f"{number:.2f}"')


@check50.check(exists)
def rounding():
    """10 delat med 3 ger 3.33"""
    check_quotient("10", "3", "3.33")


@check50.check(exists)
def negative():
    """-9 delat med 4 ger -2.25"""
    check_quotient("-9", "4", "-2.25")


@check50.check(exists)
def zero():
    """1 delat med 0 ger "Cannot divide by zero\""""
    check_quotient("1", "0", "Cannot divide by zero",
                   help="Vilket undantag får du när du delar med 0? Fånga det med try/except.")


@check50.check(exists)
def not_integer():
    """3 och sedan two ger "That is not an integer\""""
    check_quotient("3", "two", "That is not an integer",
                   help="Vilket undantag får du av int(\"two\")? Fånga det med try/except.")
