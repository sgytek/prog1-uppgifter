import re
import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Reads numbers (one per line) until the user types an empty line.
# Then prints "Mean: <mean>" and "Median: <median>" with two decimals.
# Uses the statistics module.


def check_stats(numbers, mean, median):
    expected = f"Mean: {mean}\nMedian: {median}"
    Run("python3 stats.py", numbers + [""]) \
        .expect_output(rf"Mean: {re.escape(mean)}\b", expected, swedish=rf"Medel: {re.escape(mean)}\b") \
        .expect_output(rf"Median: {re.escape(median)}\b", expected) \
        .expect_exit(0)


@check50.check()
def exists():
    """stats.py finns"""
    check50.exists("stats.py")


@check50.check(exists)
def odd_count():
    """3, 1, 2 och en tom rad ger medel 2.00 och median 2.00"""
    check_stats(["3", "1", "2"], "2.00", "2.00")


@check50.check(exists)
def even_count():
    """1, 2, 3, 10 och en tom rad ger medel 4.00 och median 2.50"""
    check_stats(["1", "2", "3", "10"], "4.00", "2.50")


@check50.check(exists)
def decimals():
    """1.5, 2 och en tom rad ger medel 1.75 och median 1.75"""
    check_stats(["1.5", "2"], "1.75", "1.75")


@check50.check(exists)
def keeps_asking():
    """frågar efter fler tal så länge ingen tom rad skrivs"""
    Run("python3 stats.py", ["4", "5"]).expect_waiting(
        help="Programmet ska fortsätta fråga tills användaren skriver en tom rad.")
