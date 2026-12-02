import check50

# Frågar efter en rad text, lägger till den sist i filen dagbok.txt (en rad per
# anteckning) och skriver sedan ut alla anteckningar numrerade: "1. <text>".


@check50.check()
def finns():
    """dagbok.py finns"""
    check50.exists("dagbok.py")


@check50.check(finns)
def skapar_fil():
    """första anteckningen skapar dagbok.txt"""
    import os
    if os.path.exists("dagbok.txt"):
        os.remove("dagbok.txt")
    check50.run("python3 dagbok.py").stdin("Första dagen", prompt=False) \
        .stdout("1. Första dagen", regex=False).exit(0)
    check50.exists("dagbok.txt")
    with open("dagbok.txt", encoding="utf-8") as f:
        innehall = f.read()
    if innehall.strip() != "Första dagen":
        raise check50.Mismatch("Första dagen\n", innehall)


@check50.check(skapar_fil)
def lagger_till():
    """andra anteckningen läggs till sist och båda skrivs ut"""
    check50.run("python3 dagbok.py").stdin("Andra dagen", prompt=False) \
        .stdout("1. Första dagen", regex=False) \
        .stdout("2. Andra dagen", regex=False).exit(0)
    with open("dagbok.txt", encoding="utf-8") as f:
        rader = f.read().splitlines()
    if rader != ["Första dagen", "Andra dagen"]:
        raise check50.Mismatch("Första dagen\nAndra dagen\n", "\n".join(rader) + "\n")
