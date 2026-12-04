import check50

# Två heltal -> det största, eller "Lika". Övar på if/elif/else och jämförelser.
# Testet 9/10 fångar elever som glömt int() (strängjämförelse ger "9" > "10").

def storst(a, b, ratt):
    check50.run("python3 largest.py").stdin(a, prompt=False).stdin(b, prompt=False).stdout(rf"(?<![\w-]){ratt}\s*$", ratt + "\n").exit(0)

@check50.check()
def finns():
    """largest.py finns"""
    check50.exists("largest.py")

@check50.check(finns)
def andra_storst():
    """3 och 8 ger 8"""
    storst("3", "8", "8")

@check50.check(finns)
def forsta_storst():
    """8 och 3 ger 8"""
    storst("8", "3", "8")

@check50.check(finns)
def lika():
    """4 och 4 ger Lika"""
    storst("4", "4", "Lika")

@check50.check(finns)
def negativa():
    """-2 och -5 ger -2"""
    storst("-2", "-5", "-2")

@check50.check(finns)
def int_falla():
    """9 och 10 ger 10 (glömt int()?)"""
    storst("9", "10", "10")
