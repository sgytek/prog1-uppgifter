import check50

# Frågar efter en rad text, lägger till den sist i filen diary.txt (en rad per
# anteckning) och skriver sedan ut alla anteckningar numrerade: "1. <text>".


@check50.check()
def finns():
    """diary.py finns"""
    check50.exists("diary.py")


@check50.check(finns)
def skapar_fil():
    """första anteckningen skapar diary.txt"""
    import os
    if os.path.exists("diary.txt"):
        os.remove("diary.txt")
    check50.run("python3 diary.py").stdin("Första dagen", prompt=False) \
        .stdout("1. Första dagen", regex=False).exit(0)
    check50.exists("diary.txt")
    with open("diary.txt", encoding="utf-8") as f:
        innehall = f.read()
    if innehall.strip() != "Första dagen":
        raise check50.Mismatch("Första dagen\n", innehall)


@check50.check(skapar_fil)
def lagger_till():
    """andra anteckningen läggs till sist och båda skrivs ut"""
    check50.run("python3 diary.py").stdin("Andra dagen", prompt=False) \
        .stdout("1. Första dagen", regex=False) \
        .stdout("2. Andra dagen", regex=False).exit(0)
    with open("diary.txt", encoding="utf-8") as f:
        rader = f.read().splitlines()
    if rader != ["Första dagen", "Andra dagen"]:
        raise check50.Mismatch("Första dagen\nAndra dagen\n", "\n".join(rader) + "\n")
