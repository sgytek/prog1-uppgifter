# storst

[← Del 2](../delar/del2.md)

Skriv `storst.py` som läser in två heltal (ett per rad) och skriver ut det största av dem. Är talen lika stora ska programmet skriva `Lika`.

```
$ python storst.py
Första talet: 3
Andra talet: 8
8
```

```
$ python storst.py
Första talet: 4
Andra talet: 4
Lika
```

Använd `if`, `elif` och `else`. Funktionen `max()` är inte tillåten den här gången!

Fundera: vad skriver ditt program ut för 9 och 10 om du glömmer `int()`? Prova!

## Kom igång

Står du i grenen `del2`? Se [Del 2](../delar/del2.md), steg 1. Skapa sedan uppgiftens mapp och fil i terminalen i VS Code:

```
cd ~/prog1
mkdir storst
cd storst
code storst.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv, med flera olika inmatningar:

```
python storst.py
```

(Mac: `python3` i stället för `python`.)

Spara en commit när något fungerar, och gärna ofta:

```
git add -A
git commit -m "storst: beskriv vad du har gjort"
```

## Testa på GitHub

När du tycker att uppgiften är klar, pusha:

```
git push -u origin del2
```

Gå till ditt repo på GitHub och klicka på fliken **Actions**. Efter ungefär en minut får din push en grön bock ✓ eller ett rött kryss ✗. Klicka på den för att se resultatet för `storst`.

**Rött?** Läs vad testet väntade sig och vad ditt program skrev ut. Rätta, kör programmet själv igen, och gör `git add`, `git commit` och `git push` igen. Uppgiften är klar när `storst` är grön.

Gå sedan tillbaka till [Del 2](../delar/del2.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
