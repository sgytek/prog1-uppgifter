import re
import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Based on CS50P's "Making Faces". Reads a line of text and prints it with :)
# replaced by 🙂 and :( replaced by 🙁. Students write the functions convert(text)
# and main(), but the tests only check the output.


def check_faces(text, expected):
    Run("python3 faces.py", [text]) \
        .expect_output(rf"{re.escape(expected)}\s*$", expected).expect_exit(0)


@check50.check()
def exists():
    """faces.py finns"""
    check50.exists("faces.py")


@check50.check(exists)
def happy():
    """"Hello :)" ger "Hello 🙂\""""
    check_faces("Hello :)", "Hello 🙂")


@check50.check(exists)
def sad():
    """"Goodbye :(" ger "Goodbye 🙁\""""
    check_faces("Goodbye :(", "Goodbye 🙁")


@check50.check(exists)
def both():
    """"Hello :) Goodbye :(" ger "Hello 🙂 Goodbye 🙁\""""
    check_faces("Hello :) Goodbye :(", "Hello 🙂 Goodbye 🙁")


@check50.check(exists)
def no_faces():
    """text utan ansikten skrivs ut oförändrad: "Hello there" ger "Hello there\""""
    check_faces("Hello there", "Hello there")
