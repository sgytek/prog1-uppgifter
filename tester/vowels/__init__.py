import shutil

import check50
import check50.py

# Students write vowels.py with the function count_vowels(text), which counts the
# vowels a e i o u y å ä ö (upper and lower case), and test_vowels.py with their own
# pytest tests. Their tests must pass on a correct function and catch the bugs below.

BUGS = {
    "inte räknar stora bokstäver": '''
def count_vowels(text):
    return sum(1 for char in text if char in "aeiouyåäö")
''',
    "inte räknar å, ä och ö": '''
def count_vowels(text):
    return sum(1 for char in text.lower() if char in "aeiouy")
''',
    "inte räknar y": '''
def count_vowels(text):
    return sum(1 for char in text.lower() if char in "aeiouåäö")
''',
}


@check50.check()
def exists():
    """vowels.py och test_vowels.py finns"""
    check50.exists("vowels.py")
    check50.exists("test_vowels.py")


@check50.check(exists)
def importable():
    """vowels.py går att importera och har funktionen count_vowels"""
    try:
        module = check50.py.import_("vowels.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som läser in text under  if __name__ == "__main__":')
    if not hasattr(module, "count_vowels"):
        raise check50.Failure("hittade ingen funktion som heter count_vowels")


@check50.check(importable)
def function():
    """count_vowels räknar rätt"""
    module = check50.py.import_("vowels.py")
    for text, expected in [("hello", 2), ("Python", 2), ("ÅÄÖ åäö", 6), ("", 0), ("rhythm", 1)]:
        actual = module.count_vowels(text)
        if actual != expected:
            raise check50.Failure(f'count_vowels("{text}") gav {actual!r}, väntade sig {expected}')


@check50.check(function)
def own_tests_pass():
    """dina tester i test_vowels.py går igenom"""
    code = check50.run("python3 -m pytest -q test_vowels.py").exit()
    if code == 5:
        raise check50.Failure("pytest hittade inga tester",
                              help="Testfunktionerna måste heta något som börjar med test_.")
    if code != 0:
        raise check50.Failure("minst ett av dina tester går inte igenom",
                              help="Kör  python -m pytest test_vowels.py  och läs vad som är fel.")


def check_bug(name):
    # Python can otherwise import the student's correct vowels.py from __pycache__,
    # if the buggy file has the same size and is written within the same second.
    shutil.rmtree("__pycache__", ignore_errors=True)
    with open("vowels.py", "w", encoding="utf-8") as f:
        f.write(BUGS[name])
    if check50.run("python3 -m pytest -q test_vowels.py").exit() == 0:
        raise check50.Failure(
            f"dina tester gick igenom på en felaktig funktion som {name}",
            help="Lägg till ett test som skulle ha upptäckt felet.")


@check50.check(own_tests_pass)
def catches_uppercase():
    """dina tester upptäcker en funktion som inte räknar stora bokstäver"""
    check_bug("inte räknar stora bokstäver")


@check50.check(own_tests_pass)
def catches_aao():
    """dina tester upptäcker en funktion som inte räknar å, ä och ö"""
    check_bug("inte räknar å, ä och ö")


@check50.check(own_tests_pass)
def catches_y():
    """dina tester upptäcker en funktion som inte räknar y"""
    check_bug("inte räknar y")
