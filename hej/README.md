# hej

[← Del 1](../delar/del1.md)

Skriv `hej.py` som frågar efter ett namn och hälsar.

```
$ python hej.py
Vad heter du? Ada
Hej, Ada!
```

Exakt format: `Hej, NAMN!` (kommatecken och utropstecken). Prompten får se ut hur du vill.

## Kom igång

Står du i grenen `del1`? Se [Del 1](../delar/del1.md), steg 1. Skapa sedan uppgiftens mapp och fil i terminalen i VS Code:

```
cd ~/prog1
mkdir hej
cd hej
code hej.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv, med flera olika inmatningar:

```
python hej.py
```

(Mac: `python3` i stället för `python`.)

Spara en commit när något fungerar, och gärna ofta:

```
git add -A
git commit -m "hej: beskriv vad du har gjort"
```

## Testa på GitHub

När du tycker att uppgiften är klar, pusha:

```
git push -u origin del1
```

Gå till ditt repo på GitHub och klicka på fliken **Actions**. Efter ungefär en minut får din push en grön bock ✓ eller ett rött kryss ✗. Klicka på den för att se resultatet för `hej`.

**Rött?** Läs vad testet väntade sig och vad ditt program skrev ut. Rätta, kör programmet själv igen, och gör `git add`, `git commit` och `git push` igen. Uppgiften är klar när `hej` är grön.

Gå sedan tillbaka till [Del 1](../delar/del1.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
