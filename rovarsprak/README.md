# rövarspråket

[← Del 3](../delar/del3.md)

Skriv `rovarsprak.py` med en **funktion** `rovarsprak(text)` som returnerar texten på rövarspråket:
varje konsonant dubbleras med ett `o` emellan (`h` → `hoh`). Vokalerna (`a e i o u y å ä ö`), mellanslag och andra tecken lämnas som de är. Versaler behålls (`B` → `BoB`).

```python
rovarsprak("hej")   # "hohejoj"
rovarsprak("Bo")    # "BoBo"
```

Programmet ska också kunna köras och fråga efter en text – men lägg den delen under

```python
if __name__ == "__main__":
    ...
```

så att testerna kan importera din funktion utan att programmet väntar på input.

```
$ python3 rovarsprak.py
Text: hej på dig
hohejoj popå dodigog
```

Tips: gå igenom texten tecken för tecken med en `for`-loop och bygg upp en ny sträng.

## Kom igång

Står du i grenen `del3`? Se [Del 3](../delar/del3.md), steg 1. Skapa sedan uppgiftens mapp och fil i ditt repo i cs50.dev:

```
cd
cd prog1
mkdir rovarsprak
cd rovarsprak
code rovarsprak.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv:

```
python3 rovarsprak.py
```

## Testa

När programmet fungerar, stå kvar i mappen `rovarsprak` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/rovarsprak
```

## Spara till GitHub

När allt är grönt:

```
cd
cd prog1
git add .
git commit -m "rovarsprak klar"
git push -u origin del3
```

Gå sedan tillbaka till [Del 3](../delar/del3.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
