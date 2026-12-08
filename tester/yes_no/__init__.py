import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run, english_or_swedish  # noqa: E402

# Yes/no answer -> "Great!", "Too bad!" or "Answer yes or no".
# Practises string comparison, or, .lower() and .strip().
#
# Before 2026-12-08 the task was in Swedish: ja/j/nej/n -> "Vad kul!", "Synd!" or
# "Svara ja eller nej". Solutions like that still pass: every check is also run
# with the Swedish input and output if the English one fails.

SWEDISH_INPUT = {"yes": "ja", "y": "j", "no": "nej", "n": "n", "YES": "JA",
                 "  No  ": "  Nej  ", "maybe": "kanske", "yeah": "jaha"}
SWEDISH_OUTPUT = {"Great!": "Vad kul!", "Too bad!": "Synd!", "Answer yes or no": "Svara ja eller nej"}


def run_answer(text, expected, help=None):
    Run("python3 yes_no.py", [text]) \
        .expect_output(rf"{expected}\s*$", expected, help=help).expect_exit(0)


def check_answer(text, expected, help=None):
    english_or_swedish(
        lambda: run_answer(text, expected, help),
        lambda: run_answer(SWEDISH_INPUT[text], SWEDISH_OUTPUT[expected]))


@check50.check()
def exists():
    """yes_no.py finns"""
    check50.exists("yes_no.py")


@check50.check(exists)
def yes():
    """yes ger "Great!\""""
    check_answer("yes", "Great!")


@check50.check(exists)
def y():
    """y ger "Great!\""""
    check_answer("y", "Great!")


@check50.check(exists)
def no():
    """no ger "Too bad!\""""
    check_answer("no", "Too bad!")


@check50.check(exists)
def n():
    """n ger "Too bad!\""""
    check_answer("n", "Too bad!")


@check50.check(exists)
def uppercase():
    """YES (stora bokstäver) ger "Great!\""""
    check_answer("YES", "Great!", help="Stora och små bokstäver ska inte spela roll. Tips: .lower()")


@check50.check(exists)
def spaces():
    """"  No  " (mellanslag runt svaret) ger "Too bad!\""""
    check_answer("  No  ", "Too bad!", help="Mellanslag runt svaret ska inte spela roll. Tips: .strip()")


@check50.check(exists)
def other():
    """maybe ger "Answer yes or no\""""
    check_answer("maybe", "Answer yes or no")


@check50.check(exists)
def yeah():
    """yeah ger "Answer yes or no\""""
    check_answer("yeah", "Answer yes or no",
                 help='Bara exakt "yes" eller "y" räknas som ja. "yeah" börjar med y men är inte "y".')
