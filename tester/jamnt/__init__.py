import check50

# Heltal -> "jämnt" eller "udda". Övar på if/else och %.

def svar(tal, ratt):
    check50.run("python3 jamnt.py").stdin(tal, prompt=False).stdout(rf"(?<!\w){ratt}\s*$", ratt + "\n").exit(0)

@check50.check()
def finns():
    """jamnt.py finns"""
    check50.exists("jamnt.py")

@check50.check(finns)
def tolv():
    """12 ger jämnt"""
    svar("12", "jämnt")

@check50.check(finns)
def sju():
    """7 ger udda"""
    svar("7", "udda")

@check50.check(finns)
def noll():
    """0 ger jämnt"""
    svar("0", "jämnt")

@check50.check(finns)
def negativ():
    """-3 ger udda"""
    svar("-3", "udda")
