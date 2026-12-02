# summera

[← Del 1](../delar/del1.md)

Skriv `summera.py` som läser in två heltal (ett per rad) och skriver ut summan.

```
$ python summera.py
Första talet: 2
Andra talet: 3
5
```

Fundera: vad händer om du glömmer `int()`? Prova!

## Kom igång

Står du i grenen `del1`? Se [Del 1](../delar/del1.md), steg 1. Skapa sedan uppgiftens mapp och fil i terminalen i VS Code:

```
cd ~/prog1
mkdir summera
cd summera
code summera.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv, med flera olika inmatningar:

```
python summera.py
```

(Mac: `python3` i stället för `python`.)

Spara en commit när något fungerar, och gärna ofta:

```
git add -A
git commit -m "summera: beskriv vad du har gjort"
```

## Testa på GitHub

När du tycker att uppgiften är klar, pusha:

```
git push -u origin del1
```

Gå till ditt repo på GitHub och klicka på fliken **Actions**. Efter ungefär en minut får din push en grön bock ✓ eller ett rött kryss ✗. Klicka på den för att se resultatet för `summera`.

**Rött?** Läs vad testet väntade sig och vad ditt program skrev ut. Rätta, kör programmet själv igen, och gör `git add`, `git commit` och `git push` igen. Uppgiften är klar när `summera` är grön.

Gå sedan tillbaka till [Del 1](../delar/del1.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
