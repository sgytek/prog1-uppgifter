import check50

# Läser tal (ett per rad) tills användaren skriver en tom rad.
# Skriver sedan "Medel: <medel>" och "Median: <median>" med två decimaler.
# Använder modulen statistics.


def statistik(tal, medel, median):
    process = check50.run("python3 statistik.py")
    for t in tal:
        process.stdin(t, prompt=False)
    process.stdin("", prompt=False) \
        .stdout(rf"Medel: {medel}\b", f"Medel: {medel}\n") \
        .stdout(rf"Median: {median}\b", f"Median: {median}\n").exit(0)


@check50.check()
def finns():
    """statistik.py finns"""
    check50.exists("statistik.py")


@check50.check(finns)
def udda():
    """3, 1, 2 ger medel 2.00 och median 2.00"""
    statistik(["3", "1", "2"], r"2\.00", r"2\.00")


@check50.check(finns)
def jamnt():
    """1, 2, 3, 10 ger medel 4.00 och median 2.50"""
    statistik(["1", "2", "3", "10"], r"4\.00", r"2\.50")


@check50.check(finns)
def decimaltal():
    """1.5 och 2 ger medel 1.75 och median 1.75"""
    statistik(["1.5", "2"], r"1\.75", r"1\.75")


@check50.check(finns)
def fortsatter():
    """fortsätter fråga tills en tom rad skrivs"""
    check50.run("python3 statistik.py").stdin("4", prompt=False).stdin("5", prompt=False).reject()
