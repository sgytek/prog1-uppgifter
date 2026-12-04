import check50

def summa(a, b, svar):
    check50.run("python3 addition.py").stdin(a, prompt=False).stdin(b, prompt=False).stdout(rf"(?<![\d-]){svar}(?!\d)", f"{svar}\n").exit(0)

@check50.check()
def finns():
    """addition.py finns"""
    check50.exists("addition.py")

@check50.check(finns)
def enkel():
    """2 och 3 ger 5"""
    summa("2", "3", "5")

@check50.check(finns)
def negativ():
    """-7 och 4 ger -3"""
    summa("-7", "4", "-3")

@check50.check(finns)
def stora():
    """1000000 och 2345678 ger 3345678"""
    summa("1000000", "2345678", "3345678")
