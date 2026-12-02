import check50
import check50.py

# Eleven skriver vokaler.py med funktionen antal_vokaler(text), som räknar vokalerna
# a e i o u y å ä ö (stora och små), och test_vokaler.py med egna tester för pytest.
# Elevens tester ska gå igenom på en korrekt funktion och upptäcka buggarna nedan.

BUGGAR = {
    "inte räknar stora bokstäver": '''
def antal_vokaler(text):
    return sum(1 for tecken in text if tecken in "aeiouyåäö")
''',
    "inte räknar å, ä och ö": '''
def antal_vokaler(text):
    return sum(1 for tecken in text.lower() if tecken in "aeiouy")
''',
    "inte räknar y": '''
def antal_vokaler(text):
    return sum(1 for tecken in text.lower() if tecken in "aeiouåäö")
''',
}


@check50.check()
def finns():
    """vokaler.py och test_vokaler.py finns"""
    check50.exists("vokaler.py")
    check50.exists("test_vokaler.py")


@check50.check(finns)
def importerbar():
    """vokaler.py går att importera och har funktionen antal_vokaler"""
    try:
        modul = check50.py.import_("vokaler.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som läser in text under  if __name__ == "__main__":')
    if not hasattr(modul, "antal_vokaler"):
        raise check50.Failure("hittade ingen funktion som heter antal_vokaler")


@check50.check(importerbar)
def funktionen():
    """antal_vokaler räknar rätt"""
    modul = check50.py.import_("vokaler.py")
    for text, svar in [("hej", 1), ("Python", 2), ("ÅÄÖ åäö", 6), ("", 0), ("rytm", 1)]:
        faktiskt = modul.antal_vokaler(text)
        if faktiskt != svar:
            raise check50.Failure(f'antal_vokaler("{text}") gav {faktiskt!r}, väntade sig {svar}')


@check50.check(funktionen)
def egna_tester_gar_igenom():
    """dina tester i test_vokaler.py går igenom"""
    kod = check50.run("python3 -m pytest -q test_vokaler.py").exit()
    if kod == 5:
        raise check50.Failure("pytest hittade inga tester",
                              help="Testfunktionerna måste heta något som börjar med test_.")
    if kod != 0:
        raise check50.Failure("minst ett av dina tester går inte igenom",
                              help="Kör  python -m pytest test_vokaler.py  och läs vad som är fel.")


def bugg(namn):
    with open("vokaler.py", "w", encoding="utf-8") as f:
        f.write(BUGGAR[namn])
    if check50.run("python3 -m pytest -q test_vokaler.py").exit() == 0:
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
