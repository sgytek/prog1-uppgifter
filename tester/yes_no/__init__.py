import check50

# Ja/nej-svar -> "Vad kul!", "Synd!" eller "Svara ja eller nej".
# Övar på strängjämförelse, or, .lower() och .strip().

def svar(text, ratt):
    check50.run("python3 yes_no.py").stdin(text, prompt=False).stdout(rf"{ratt}\s*$", ratt + "\n").exit(0)

@check50.check()
def finns():
    """yes_no.py finns"""
    check50.exists("yes_no.py")

@check50.check(finns)
def ja():
    """"ja" ger "Vad kul!\""""
    svar("ja", "Vad kul!")

@check50.check(finns)
def j():
    """"j" ger "Vad kul!\""""
    svar("j", "Vad kul!")

@check50.check(finns)
def nej():
    """"nej" ger "Synd!\""""
    svar("nej", "Synd!")

@check50.check(finns)
def versaler():
    """"JA" ger "Vad kul!" (stora bokstäver)"""
    svar("JA", "Vad kul!")

@check50.check(finns)
def mellanslag():
    """"  Nej  " ger "Synd!" (mellanslag)"""
    svar("  Nej  ", "Synd!")

@check50.check(finns)
def annat():
    """"kanske" ger "Svara ja eller nej\""""
    svar("kanske", "Svara ja eller nej")

@check50.check(finns)
def jaha():
    """"jaha" ger "Svara ja eller nej\""""
    svar("jaha", "Svara ja eller nej")
