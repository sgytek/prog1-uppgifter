import re

import check50

# Efter CS50P:s "Making Faces". Läser en rad text och skriver ut den med :) ersatt
# av 🙂 och :( ersatt av 🙁. Eleven ska skriva funktionerna convert(text) och main(),
# men testerna kontrollerar bara utskriften.


def ansikten(text, svar):
    check50.run("python3 faces.py").stdin(text, prompt=False) \
        .stdout(rf"{re.escape(svar)}\s*$", svar + "\n").exit(0)


@check50.check()
def finns():
    """faces.py finns"""
    check50.exists("faces.py")


@check50.check(finns)
def glad():
    """"Hej :)" ger "Hej 🙂\""""
    ansikten("Hej :)", "Hej 🙂")


@check50.check(finns)
def ledsen():
    """"Hej då :(" ger "Hej då 🙁\""""
    ansikten("Hej då :(", "Hej då 🙁")


@check50.check(finns)
def bada():
    """"Hej :) Hej då :(" ger "Hej 🙂 Hej då 🙁\""""
    ansikten("Hej :) Hej då :(", "Hej 🙂 Hej då 🙁")


@check50.check(finns)
def inga():
    """text utan ansikten skrivs ut oförändrad"""
    ansikten("Hej på dig", "Hej på dig")
