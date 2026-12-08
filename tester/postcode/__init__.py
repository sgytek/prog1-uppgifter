import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Asks for a postcode and prints "Valid" or "Invalid".
# Valid: five digits, optionally with a space after the first three
# ("123 45" or "12345"). The first digit must not be 0. Spaces around the
# whole answer are ignored.


SWEDISH = {"Valid": "Giltigt", "Invalid": "Ogiltigt"}


def check_postcode(text, expected, help=None):
    Run("python3 postcode.py", [text]) \
        .expect_output(rf"(?<![A-Za-z]){expected}", expected, help=help,
                       swedish=rf"(?<![A-Za-z]){SWEDISH[expected]}").expect_exit(0)


@check50.check()
def exists():
    """postcode.py finns"""
    check50.exists("postcode.py")


@check50.check(exists)
def with_space():
    """752 37 ger Valid"""
    check_postcode("752 37", "Valid")


@check50.check(exists)
def without_space():
    """75237 ger Valid"""
    check_postcode("75237", "Valid")


@check50.check(exists)
def surrounding_spaces():
    """"  752 37 " (mellanslag runt) ger Valid"""
    check_postcode("  752 37 ", "Valid", help="Mellanslag runt hela svaret ska inte spela roll. Tips: .strip()")


@check50.check(exists)
def too_short():
    """7523 (fyra siffror) ger Invalid"""
    check_postcode("7523", "Invalid")


@check50.check(exists)
def too_long():
    """752370 (sex siffror) ger Invalid"""
    check_postcode("752370", "Invalid", help="Använder du re.search? re.fullmatch kräver att hela texten matchar.")


@check50.check(exists)
def wrong_place():
    """75 237 (mellanslag på fel plats) ger Invalid"""
    check_postcode("75 237", "Invalid")


@check50.check(exists)
def letter():
    """752 3A (en bokstav) ger Invalid"""
    check_postcode("752 3A", "Invalid")


@check50.check(exists)
def leading_zero():
    """052 37 ger Invalid (inget postnummer börjar med 0)"""
    check_postcode("052 37", "Invalid")
