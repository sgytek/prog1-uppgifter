import check50

# Poäng 0-100 -> betyg. Gränser: A>=90, B>=80, C>=70, D>=60, E>=50, annars F.
# Ogiltig indata (<0 eller >100) ska ge "Ogiltig poäng".

def betyg(poang, svar):
    check50.run("python3 betyg.py").stdin(poang, prompt=False).stdout(rf"\b{svar}\b", svar + "\n").exit(0)

@check50.check()
def finns():
    """betyg.py finns"""
    check50.exists("betyg.py")

@check50.check(finns)
def a():
    """95 poäng ger A"""
    betyg("95", "A")

@check50.check(finns)
def c():
    """75 poäng ger C"""
    betyg("75", "C")

@check50.check(finns)
def f():
    """30 poäng ger F"""
    betyg("30", "F")

@check50.check(finns)
def grans():
    """exakt 50 poäng ger E (gränsfall)"""
    betyg("50", "E")

@check50.check(finns)
def grans_under():
    """49 poäng ger F (gränsfall)"""
    betyg("49", "F")

@check50.check(finns)
def ogiltig():
    """105 poäng ger "Ogiltig poäng\""""
    check50.run("python3 betyg.py").stdin("105", prompt=False).stdout("Ogiltig poäng").exit(0)
