# jamnt

[← Del 2](../delar/del2.md)

Skriv `jamnt.py` som läser in ett heltal och skriver ut `jämnt` om talet är jämnt och `udda` om det är udda.

```
$ python jamnt.py
Skriv ett tal: 7
udda
```

```
$ python jamnt.py
Skriv ett tal: 12
jämnt
```

Tips: operatorn `%` ger resten vid division. Vad blir `12 % 2`? Och `7 % 2`?

Fundera: är 0 jämnt? Är -3 udda?

## Kom igång

Står du i grenen `del2`? Se [Del 2](../delar/del2.md), steg 1. Skapa sedan uppgiftens mapp och fil i terminalen i VS Code:

```
cd ~/prog1
mkdir jamnt
cd jamnt
code jamnt.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv, med flera olika inmatningar:

```
python jamnt.py
```

(Mac: `python3` i stället för `python`.)

Spara en commit när något fungerar, och gärna ofta:

```
git add -A
git commit -m "jamnt: beskriv vad du har gjort"
```

## Testa på GitHub

När du tycker att uppgiften är klar, pusha:

```
git push -u origin del2
```

Gå till ditt repo på GitHub och klicka på fliken **Actions**. Efter ungefär en minut får din push en grön bock ✓ eller ett rött kryss ✗. Klicka på den för att se resultatet för `jamnt`.

**Rött?** Läs vad testet väntade sig och vad ditt program skrev ut. Rätta, kör programmet själv igen, och gör `git add`, `git commit` och `git push` igen. Uppgiften är klar när `jamnt` är grön.

Gå sedan tillbaka till [Del 2](../delar/del2.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
