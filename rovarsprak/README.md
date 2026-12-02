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
$ python rovarsprak.py
Text: hej på dig
hohejoj popå dodigog
```

Tips: gå igenom texten tecken för tecken med en `for`-loop och bygg upp en ny sträng.

## Kom igång

Står du i grenen `del3`? Se [Del 3](../delar/del3.md), steg 1. Skapa sedan uppgiftens mapp och fil i terminalen i VS Code:

```
cd ~/prog1
mkdir rovarsprak
cd rovarsprak
code rovarsprak.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv, med flera olika inmatningar:

```
python rovarsprak.py
```

(Mac: `python3` i stället för `python`.)

Spara en commit när något fungerar, och gärna ofta:

```
git add -A
git commit -m "rovarsprak: beskriv vad du har gjort"
```

## Testa på GitHub

När du tycker att uppgiften är klar, pusha:

```
git push -u origin del3
```

Gå till ditt repo på GitHub och klicka på fliken **Actions**. Efter ungefär en minut får din push en grön bock ✓ eller ett rött kryss ✗. Klicka på den för att se resultatet för `rovarsprak`.

**Rött?** Läs vad testet väntade sig och vad ditt program skrev ut. Rätta, kör programmet själv igen, och gör `git add`, `git commit` och `git push` igen. Uppgiften är klar när `rovarsprak` är grön.

Gå sedan tillbaka till [Del 3](../delar/del3.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
