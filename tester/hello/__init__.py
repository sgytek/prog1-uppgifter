import check50

@check50.check()
def finns():
    """hello.py finns"""
    check50.exists("hello.py")

@check50.check(finns)
def ada():
    """svarar "Hej, Ada!" när namnet är Ada"""
    check50.run("python3 hello.py").stdin("Ada", prompt=False).stdout(r"Hej, Ada!\s*$", "Hej, Ada!\n").exit(0)

@check50.check(finns)
def annat_namn():
    """fungerar med ett annat namn (Zlatan)"""
    check50.run("python3 hello.py").stdin("Zlatan", prompt=False).stdout(r"Hej, Zlatan!\s*$", "Hej, Zlatan!\n").exit(0)
