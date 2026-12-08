import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Asks for a name and prints "Hello, <name>!".


def check_greeting(name):
    Run("python3 hello.py", [name]) \
        .expect_output(rf"Hello, {name}!\s*$", f"Hello, {name}!", swedish=rf"Hej, {name}!\s*$").expect_exit(0)


@check50.check()
def exists():
    """hello.py finns"""
    check50.exists("hello.py")


@check50.check(exists)
def ada():
    """Ada ger "Hello, Ada!\""""
    check_greeting("Ada")


@check50.check(exists)
def other_name():
    """fungerar med ett annat namn: Zlatan ger "Hello, Zlatan!\""""
    check_greeting("Zlatan")
