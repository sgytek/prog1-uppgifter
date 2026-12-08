import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Reads two integers (one per line) and prints their sum.


def check_sum(a, b, expected):
    Run("python3 addition.py", [a, b]) \
        .expect_output(rf"(?<![\d-]){expected}(?!\d)", expected).expect_exit(0)


@check50.check()
def exists():
    """addition.py finns"""
    check50.exists("addition.py")


@check50.check(exists)
def simple():
    """2 och 3 ger 5"""
    check_sum("2", "3", "5")


@check50.check(exists)
def negative():
    """-7 och 4 ger -3"""
    check_sum("-7", "4", "-3")


@check50.check(exists)
def large():
    """1000000 och 2345678 ger 3345678"""
    check_sum("1000000", "2345678", "3345678")
