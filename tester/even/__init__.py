import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Integer -> "even" or "odd". Practises if/else and %.


SWEDISH = {"even": "jämnt", "odd": "udda"}


def check_parity(number, expected):
    Run("python3 even.py", [number]) \
        .expect_output(rf"(?<!\w){expected}\s*$", expected,
                       swedish=rf"(?<!\w){SWEDISH[expected]}\s*$").expect_exit(0)


@check50.check()
def exists():
    """even.py finns"""
    check50.exists("even.py")


@check50.check(exists)
def twelve():
    """12 ger even"""
    check_parity("12", "even")


@check50.check(exists)
def seven():
    """7 ger odd"""
    check_parity("7", "odd")


@check50.check(exists)
def zero():
    """0 ger even"""
    check_parity("0", "even")


@check50.check(exists)
def negative():
    """-3 ger odd"""
    check_parity("-3", "odd")
