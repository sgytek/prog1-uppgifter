"""Bygger kursfilen som läggs i elevernas repon, så att Copilot kan läsa uppgifterna.

Kursfilen är README.md och info/hjalp.md från det här repot, i en fil, med alla
länkar omskrivna till fulla adresser på GitHub. Under varje uppgift och
föreläsning står en länk till samma ställe på webben, som Copilot hänvisar till.

    python3 verktyg/bygg_kursfil.py                 # skriver mall/kurs/README.md
    python3 verktyg/bygg_kursfil.py annan/fil.md    # skriver dit i stället

uppdatera_elevrepon.py bygger filen själv innan den skickar ut mallen, så att
eleverna alltid får den senaste versionen av uppgiftstexterna.
"""

import posixpath
import re
import sys
from pathlib import Path

REPO = "sgytek/prog1-uppgifter"
WEBB = f"https://github.com/{REPO}"
ROT = Path(__file__).resolve().parent.parent
KALLOR = ["README.md", "info/hjalp.md"]
STANDARD_UT = ROT / "mall" / "kurs" / "README.md"

RUBRIK = re.compile(r"^(#{1,6}) (.+?)\s*$")
LANK = re.compile(r"(\]\()([^)\s]+)(\))")

HUVUD = f"""\
# Kursen: uppgifter och instruktioner

> [!NOTE]
> Den här filen är en kopia av kursens instruktioner, så att Copilot kan läsa dem.
> Ändra den inte: läraren skickar ut nya versioner. Originalet finns på
> {WEBB}. Skiljer sig de två åt är det originalet som gäller.

"""


def slug(text, anvanda):
    """Samma ankare som GitHub ger en rubrik, t.ex. 'Föreläsning 0: Variabler' → 'föreläsning-0-variabler'."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # länk → bara länktexten
    s = re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")
    n = anvanda.get(s, 0)
    anvanda[s] = n + 1
    return s if n == 0 else f"{s}-{n}"


def webbadress(kalla, mal):
    """Gör en relativ länk i kallfilen till en full adress på GitHub."""
    if re.match(r"^[a-z]+:", mal):
        return mal
    sida, _, ankare = mal.partition("#")
    if not sida:
        sida = kalla
    else:
        sida = posixpath.normpath(posixpath.join(posixpath.dirname(kalla), sida))
    bas = WEBB if sida == "README.md" else f"{WEBB}/blob/main/{sida}"
    return bas + (f"#{ankare}" if ankare else "")


def bygg(kalla):
    rader = (ROT / kalla).read_text(encoding="utf-8").splitlines()
    anvanda, ut, i_kod = {}, [], False
    for rad in rader:
        if rad.startswith("```"):
            i_kod = not i_kod
        if i_kod:
            ut.append(rad)
            continue
        rad = LANK.sub(lambda m: m.group(1) + webbadress(kalla, m.group(2)) + m.group(3), rad)
        rubrik = RUBRIK.match(rad)
        if not rubrik:
            ut.append(rad)
            continue
        niva, text = len(rubrik.group(1)), rubrik.group(2)
        ankare = slug(text, anvanda)
        # Kallfilens egen titel blir en nivå lägre, under kursfilens titel.
        ut.append("#" * min(niva + 1, 6) + " " + text)
        if text.startswith(("Föreläsning ", "Projekt")) or niva == 5:
            ut.append("")
            ut.append(f"Webben: {webbadress(kalla, '#' + ankare)}")
    return "\n".join(ut).strip() + "\n"


def bygg_kursfil(ut=STANDARD_UT):
    ut = Path(ut)
    ut.parent.mkdir(parents=True, exist_ok=True)
    text = HUVUD + "\n---\n\n".join(bygg(k) for k in KALLOR)
    ut.write_text(text, encoding="utf-8", newline="\n")
    return ut


def main():
    print(f"Skrev {bygg_kursfil(sys.argv[1] if len(sys.argv) > 1 else STANDARD_UT)}")


if __name__ == "__main__":
    main()
