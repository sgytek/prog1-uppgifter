import os
import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# Asks for a line of text, appends it to the file diary.txt (one line per entry)
# and then prints all entries numbered: "1. <text>".


def read_diary():
    with open("diary.txt", encoding="utf-8") as f:
        return f.read()


@check50.check()
def exists():
    """diary.py finns"""
    check50.exists("diary.py")


@check50.check(exists)
def creates_file():
    """första anteckningen, First day, skapar diary.txt och skrivs ut som "1. First day\""""
    if os.path.exists("diary.txt"):
        os.remove("diary.txt")
    Run("python3 diary.py", ["First day"]) \
        .expect_output("1. First day", "1. First day", regex=False).expect_exit(0)
    if not os.path.exists("diary.txt"):
        raise check50.Failure("programmet skapade inte filen diary.txt",
                              help='Öppna filen med open("diary.txt", "a"), så skapas den om den inte finns.')
    content = read_diary()
    if content.strip() != "First day":
        raise check50.Mismatch("First day\n", content,
                               help="Så här ska diary.txt se ut efter den första anteckningen.")


@check50.check(creates_file)
def appends():
    """andra anteckningen, Second day, läggs till sist och båda skrivs ut numrerade"""
    expected = "1. First day\n2. Second day"
    Run("python3 diary.py", ["Second day"]) \
        .expect_output(expected, expected, regex=False,
                       help='Öppnar du filen med "w" skrivs den över. Med "a" läggs texten till sist.') \
        .expect_exit(0)
    lines = read_diary().splitlines()
    if lines != ["First day", "Second day"]:
        raise check50.Mismatch("First day\nSecond day\n", "\n".join(lines) + "\n",
                               help="Så här ska diary.txt se ut efter två anteckningar, en per rad.")
