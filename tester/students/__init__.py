import sys
from pathlib import Path

import check50

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _terminal import Run  # noqa: E402

# python students.py FILE.csv reads a CSV file with the columns name,class,score and
# prints the students sorted by score, highest first: "<name> (<class>): <score>".
# Missing argument: sys.exit with "Usage: python students.py FILE". File does not
# exist: sys.exit with "File not found".

CSV = """name,class,score
Bo,TE1B,72
Ada,TE1A,95
Cy,TE1A,88
"""


def write_csv():
    with open("class.csv", "w", encoding="utf-8") as f:
        f.write(CSV)


@check50.check()
def exists():
    """students.py finns"""
    check50.exists("students.py")


@check50.check(exists)
def sorts():
    """python students.py class.csv skriver ut eleverna med högst poäng först"""
    write_csv()
    expected = "Ada (TE1A): 95\nCy (TE1A): 88\nBo (TE1B): 72"
    Run("python3 students.py class.csv") \
        .expect_output(r"Ada \(TE1A\): 95\s+Cy \(TE1A\): 88\s+Bo \(TE1B\): 72", expected,
                       help="Testet använder samma class.csv som i uppgiften.") \
        .expect_exit(0)


@check50.check(exists)
def no_arguments():
    """python students.py utan filnamn avslutas med "Usage: python students.py FILE\""""
    Run("python3 students.py") \
        .expect_output("Usage: python students.py FILE", "Usage: python students.py FILE", regex=False,
                       swedish="Användning: python students.py FIL",
                       help='Avsluta med sys.exit("Usage: python students.py FILE")') \
        .expect_exit(1)


@check50.check(exists)
def missing_file():
    """python students.py missing.csv (finns inte) avslutas med "File not found\""""
    Run("python3 students.py missing.csv") \
        .expect_output("File not found", "File not found", regex=False, swedish="Filen finns inte",
                       help='Fånga FileNotFoundError och avsluta med sys.exit("File not found")') \
        .expect_exit(1)
