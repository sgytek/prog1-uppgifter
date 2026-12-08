import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Score 0-100 -> grade. Limits: A>=90, B>=80, C>=70, D>=60, E>=50, otherwise F.
# Invalid input (<0 or >100) should give "Invalid score".


def check_grade(score, expected, help=None):
    Run("python3 grade.py", [score]) \
        .expect_output(rf"\b{expected}\b", expected, help=help,
                       swedish="Ogiltig poäng" if expected == "Invalid score" else None).expect_exit(0)


@check50.check()
def exists():
    """grade.py finns"""
    check50.exists("grade.py")


@check50.check(exists)
def a():
    """95 poäng ger A"""
    check_grade("95", "A")


@check50.check(exists)
def c():
    """75 poäng ger C"""
    check_grade("75", "C")


@check50.check(exists)
def f():
    """30 poäng ger F"""
    check_grade("30", "F")


@check50.check(exists)
def limit():
    """exakt 50 poäng ger E (gränsfall)"""
    check_grade("50", "E", help="50 ska ge E. Kolla om du har skrivit > där det ska vara >=.")


@check50.check(exists)
def below_limit():
    """49 poäng ger F (gränsfall)"""
    check_grade("49", "F")


@check50.check(exists)
def invalid():
    """105 poäng ger "Invalid score\""""
    check_grade("105", "Invalid score")
