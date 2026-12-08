import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Based on CS50P's "Einstein". Reads a mass in kg (an integer) and prints the
# energy in joules from E = mc², with c = 300000000 m/s. The answer is an integer.


def check_energy(mass, expected):
    Run("python3 einstein.py", [mass]) \
        .expect_output(rf"(?<![\d.]){expected}(?![\d.])", expected).expect_exit(0)


@check50.check()
def exists():
    """einstein.py finns"""
    check50.exists("einstein.py")


@check50.check(exists)
def one():
    """1 kg ger 90000000000000000"""
    check_energy("1", "90000000000000000")


@check50.check(exists)
def fourteen():
    """14 kg ger 1260000000000000000"""
    check_energy("14", "1260000000000000000")


@check50.check(exists)
def fifty():
    """50 kg ger 4500000000000000000"""
    check_energy("50", "4500000000000000000")
