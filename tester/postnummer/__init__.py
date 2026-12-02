import check50

# Frågar efter ett postnummer och skriver "Giltigt" eller "Ogiltigt".
# Giltigt: fem siffror, eventuellt med ett mellanslag efter de tre första
# ("123 45" eller "12345"). Första siffran får inte vara 0. Mellanslag runt
# hela svaret ignoreras.


def kontroll(indata, svar):
    check50.run("python3 postnummer.py").stdin(indata, prompt=False) \
        .stdout(rf"(?<!O){svar}" if svar == "Giltigt" else svar, svar + "\n").exit(0)


@check50.check()
def finns():
    """postnummer.py finns"""
    check50.exists("postnummer.py")


@check50.check(finns)
def med_mellanslag():
    """"752 37" är giltigt"""
    kontroll("752 37", "Giltigt")


@check50.check(finns)
def utan_mellanslag():
    """"75237" är giltigt"""
    kontroll("75237", "Giltigt")


@check50.check(finns)
def omgivande_mellanslag():
    """"  752 37 " är giltigt"""
    kontroll("  752 37 ", "Giltigt")


@check50.check(finns)
def for_kort():
    """"7523" är ogiltigt"""
    kontroll("7523", "Ogiltigt")


@check50.check(finns)
def for_langt():
    """"752370" är ogiltigt"""
    kontroll("752370", "Ogiltigt")


@check50.check(finns)
def fel_plats():
    """"75 237" är ogiltigt"""
    kontroll("75 237", "Ogiltigt")


@check50.check(finns)
def bokstav():
    """"752 3A" är ogiltigt"""
    kontroll("752 3A", "Ogiltigt")


@check50.check(finns)
def nolla():
    """"052 37" är ogiltigt (inget postnummer börjar med 0)"""
    kontroll("052 37", "Ogiltigt")
