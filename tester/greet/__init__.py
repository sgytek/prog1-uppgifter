import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Greets every name given as a command-line argument, one per line: "Hello, <name>!".
# Without arguments: exits with sys.exit and a message that starts with "Usage".


@check50.check()
def exists():
    """greet.py finns"""
    check50.exists("greet.py")


@check50.check(exists)
def one_name():
    """python greet.py Ada ger "Hello, Ada!\""""
    Run("python3 greet.py Ada") \
        .expect_output("Hello, Ada!", "Hello, Ada!", regex=False, swedish="Hej, Ada!").expect_exit(0)


@check50.check(exists)
def several_names():
    """python greet.py Ada Bo Cy hälsar på alla tre, en per rad"""
    expected = "Hello, Ada!\nHello, Bo!\nHello, Cy!"
    swedish = "Hej, Ada!\nHej, Bo!\nHej, Cy!"
    Run("python3 greet.py Ada Bo Cy") \
        .expect_output(expected, expected, regex=False, swedish=swedish).expect_exit(0)


@check50.check(exists)
def no_arguments():
    """python greet.py utan namn avslutas med sys.exit och ett meddelande som börjar med "Usage\""""
    Run("python3 greet.py") \
        .expect_output("Usage", 'Usage: python greet.py NAME ...', regex=False, swedish="Användning",
                       help='Avsluta med sys.exit("Usage: python greet.py NAME ...")') \
        .expect_exit(1)
