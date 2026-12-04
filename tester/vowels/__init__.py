import check50
import check50.py

# Eleven skriver vowels.py med funktionen count_vowels(text), som räknar vokalerna
# a e i o u y å ä ö (stora och små), och test_vowels.py med egna tester för pytest.
# Elevens tester ska gå igenom på en korrekt funktion och upptäcka buggarna nedan.

BUGGAR = {
    "inte räknar stora bokstäver": '''
def count_vowels(text):
    return sum(1 for tecken in text if tecken in "aeiouyåäö")
''',
    "inte räknar å, ä och ö": '''
def count_vowels(text):
    return sum(1 for tecken in text.lower() if tecken in "aeiouy")
''',
    "inte räknar y": '''
def count_vowels(text):
    return sum(1 for tecken in text.lower() if tecken in "aeiouåäö")
''',
}


@check50.check()
def finns():
    """vowels.py och test_vowels.py finns"""
    check50.exists("vowels.py")
    check50.exists("test_vowels.py")


@check50.check(finns)
def importerbar():
    """vowels.py går att importera och har funktionen count_vowels"""
    try:
        modul = check50.py.import_("vowels.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som läser in text under  if __name__ == "__main__":')
    if not hasattr(modul, "count_vowels"):
        raise check50.Failure("hittade ingen funktion som heter count_vowels")


@check50.check(importerbar)
def funktionen():
    """count_vowels räknar rätt"""
    modul = check50.py.import_("vowels.py")
    for text, svar in [("hej", 1), ("Python", 2), ("ÅÄÖ åäö", 6), ("", 0), ("rytm", 1)]:
        faktiskt = modul.count_vowels(text)
        if faktiskt != svar:
            raise check50.Failure(f'count_vowels("{text}") gav {faktiskt!r}, väntade sig {svar}')


@check50.check(funktionen)
def egna_tester_gar_igenom():
    """dina tester i test_vowels.py går igenom"""
    kod = check50.run("python3 -m pytest -q test_vowels.py").exit()
    if kod == 5:
        raise check50.Failure("pytest hittade inga tester",
                              help="Testfunktionerna måste heta något som börjar med test_.")
    if kod != 0:
        raise check50.Failure("minst ett av dina tester går inte igenom",
                              help="Kör  python -m pytest test_vowels.py  och läs vad som är fel.")


def bugg(namn):
    with open("vowels.py", "w", encoding="utf-8") as f:
        f.write(BUGGAR[namn])
    if check50.run("python3 -m pytest -q test_vowels.py").exit() == 0:
        raise check50.Failure(
            f"dina tester gick igenom på en felaktig funktion som {namn}",
            help="Lägg till ett test som skulle ha upptäckt felet.")


@check50.check(egna_tester_gar_igenom)
def hittar_versaler():
    """dina tester upptäcker en funktion som inte räknar stora bokstäver"""
    bugg("inte räknar stora bokstäver")


@check50.check(egna_tester_gar_igenom)
def hittar_aao():
    """dina tester upptäcker en funktion som inte räknar å, ä och ö"""
    bugg("inte räknar å, ä och ö")


@check50.check(egna_tester_gar_igenom)
def hittar_y():
    """dina tester upptäcker en funktion som inte räknar y"""
    bugg("inte räknar y")
