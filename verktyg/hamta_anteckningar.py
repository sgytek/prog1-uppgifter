"""Hämtar CS50P:s föreläsningsanteckningar och sparar dem som Markdown i mallen.

    pip install beautifulsoup4 markdownify
    python verktyg/hamta_anteckningar.py

Filerna hamnar i mall/anteckningar/, så att Copilot i elevernas repon kan
söka i dem när den hjälper eleverna. Kör skriptet igen om CS50 uppdaterar
anteckningarna, och pusha sedan mallen.

Anteckningarna är (c) Harvard University, licens CC BY-NC-SA 4.0. Texten
lämnas oförändrad. Bara formatet ändras, från HTML till Markdown.
"""

import datetime
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from bs4 import BeautifulSoup
from markdownify import markdownify

BAS = "https://cs50.harvard.edu/python/"
UT = Path(__file__).resolve().parent.parent / "mall" / "anteckningar"

FORELASNINGAR = [
    ("Functions, Variables", "Variabler och funktioner"),
    ("Conditionals", "Villkor"),
    ("Loops", "Loopar"),
    ("Exceptions", "Felhantering"),
    ("Libraries", "Bibliotek"),
    ("Unit Tests", "Testa din kod"),
    ("File I/O", "Filer"),
    ("Regular Expressions", "Reguljära uttryck"),
    ("Object-Oriented Programming", "Objektorienterad programmering"),
    ("Et Cetera", "Mer Python"),
]


def hamta(url):
    with urllib.request.urlopen(url, timeout=30) as svar:
        return svar.read().decode("utf-8")


def till_markdown(html, url):
    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main")
    for onodigt in main.select("#markdown-toc, h1"):
        onodigt.decompose()

    # Kodblock: ersätt med en platshållare så att markdownify inte rör koden.
    block = []
    for div in main.select("div.highlighter-rouge"):
        sprak = next((k[len("language-"):] for k in div.get("class", [])
                      if k.startswith("language-") and k != "language-plaintext"), "")
        pre = div.find("pre")
        block.append(f"```{sprak}\n{pre.get_text().rstrip()}\n```")
        div.replace_with(soup.new_string(f"\n\nKODBLOCK{len(block) - 1}\n\n"))

    # Länkar och bilder: gör relativa adresser absoluta.
    for tagg, attr in (("a", "href"), ("img", "src")):
        for el in main.find_all(tagg):
            if el.get(attr) and not re.match(r"^(https?:|mailto:|#)", el[attr]):
                el[attr] = urllib.parse.urljoin(url, el[attr])

    text = markdownify(str(main), heading_style="ATX", bullets="-")
    # Sätt tillbaka koden med samma indrag som platshållaren, så att kodblock
    # inuti listor blir rätt.
    def satt_in(traff):
        indrag = traff.group(1)
        return "\n".join(indrag + rad if rad else rad
                         for rad in block[int(traff.group(2))].splitlines())
    text = re.sub(r"^([ \t]*)KODBLOCK(\d+)[ \t]*$", satt_in, text, flags=re.M)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text


def main():
    UT.mkdir(parents=True, exist_ok=True)
    idag = datetime.date.today().isoformat()
    for nummer, (engelska, svenska) in enumerate(FORELASNINGAR):
        url = f"{BAS}notes/{nummer}/"
        print(f"Hämtar {url}")
        text = till_markdown(hamta(url), url)
        huvud = (
            f"# Föreläsning {nummer}: {svenska}\n\n"
            f"> CS50P Lecture {nummer}: {engelska}. Källa: [{url}]({url}) "
            f"(video: [{BAS}weeks/{nummer}/]({BAS}weeks/{nummer}/)).\n"
            f"> © Harvard University, licens [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). "
            f"Hämtad {idag}. Texten är oförändrad, bara konverterad till Markdown.\n\n"
        )
        (UT / f"forelasning-{nummer}.md").write_text(huvud + text + "\n", encoding="utf-8")
    print(f"Klart: {len(FORELASNINGAR)} filer i {UT}")


if __name__ == "__main__":
    sys.exit(main())
