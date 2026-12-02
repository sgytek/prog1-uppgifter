import check50

# Frågar efter ålder tills användaren skriver ett heltal som är 0 eller större.
# Skriver sedan "Om 10 år är du <ålder + 10> år."


@check50.check()
def finns():
    """alder.py finns"""
    check50.exists("alder.py")


@check50.check(finns)
def heltal():
    """15 ger "Om 10 år är du 25 år.\""""
    check50.run("python3 alder.py").stdin("15", prompt=False) \
        .stdout(r"Om 10 år är du 25 år\.", "Om 10 år är du 25 år.").exit(0)


@check50.check(finns)
def text_avvisas():
    """frågar igen när man skriver "femton\""""
    check50.run("python3 alder.py").stdin("femton", prompt=False).reject()


@check50.check(text_avvisas)
def text_sedan_heltal():
    """"femton" och sedan 15 ger "Om 10 år är du 25 år.\""""
    check50.run("python3 alder.py").stdin("femton", prompt=False).stdin("15", prompt=False) \
        .stdout(r"Om 10 år är du 25 år\.", "Om 10 år är du 25 år.").exit(0)


@check50.check(finns)
def negativt_avvisas():
    """frågar igen när man skriver -3"""
    check50.run("python3 alder.py").stdin("-3", prompt=False).reject()


@check50.check(finns)
def decimal_avvisas():
    """frågar igen när man skriver 15.5"""
    check50.run("python3 alder.py").stdin("15.5", prompt=False).reject()


@check50.check(finns)
def noll():
    """0 är en giltig ålder och ger "Om 10 år är du 10 år.\""""
    check50.run("python3 alder.py").stdin("0", prompt=False) \
        .stdout(r"Om 10 år är du 10 år\.", "Om 10 år är du 10 år.").exit(0)
