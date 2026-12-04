import check50

# Efter CS50P:s "Einstein". Läser en massa i kg (heltal) och skriver energin i
# joule enligt E = mc², med c = 300000000 m/s. Svaret är ett heltal.


def energi(massa, svar):
    check50.run("python3 einstein.py").stdin(massa, prompt=False) \
        .stdout(rf"(?<![\d.]){svar}(?![\d.])", f"{svar}\n").exit(0)


@check50.check()
def finns():
    """einstein.py finns"""
    check50.exists("einstein.py")


@check50.check(finns)
def ett():
    """1 kg ger 90000000000000000"""
    energi("1", "90000000000000000")


@check50.check(finns)
def fjorton():
    """14 kg ger 1260000000000000000"""
    energi("14", "1260000000000000000")


@check50.check(finns)
def femtio():
    """50 kg ger 4500000000000000000"""
    energi("50", "4500000000000000000")
