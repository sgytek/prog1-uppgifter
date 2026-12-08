import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Two integers -> the largest, or "Equal". Practises if/elif/else and comparisons.
# The 9/10 check catches students who forgot int() (string comparison gives "9" > "10").


def check_largest(a, b, expected, help=None):
    Run("python3 largest.py", [a, b]) \
        .expect_output(rf"(?<![\w-]){expected}\s*$", expected, help=help,
                       swedish=r"(?<![\w-])Lika\s*$" if expected == "Equal" else None).expect_exit(0)


@check50.check()
def exists():
    """largest.py finns"""
    check50.exists("largest.py")


@check50.check(exists)
def second_largest():
    """3 och 8 ger 8"""
    check_largest("3", "8", "8")


@check50.check(exists)
def first_largest():
    """8 och 3 ger 8"""
    check_largest("8", "3", "8")


@check50.check(exists)
def equal():
    """4 och 4 ger Equal"""
    check_largest("4", "4", "Equal")


@check50.check(exists)
def negatives():
    """-2 och -5 ger -2"""
    check_largest("-2", "-5", "-2")


@check50.check(exists)
def forgot_int():
    """9 och 10 ger 10"""
    check_largest("9", "10", "10",
                  help='Har du glömt int()? Som text är "9" större än "10", eftersom 9 kommer efter 1.')
