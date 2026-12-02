# summera

[← Del 1](../delar/del1.md)

Skriv `summera.py` som läser in två heltal (ett per rad) och skriver ut summan.

```
$ python3 summera.py
Första talet: 2
Andra talet: 3
5
```

Fundera: vad händer om du glömmer `int()`? Prova!

## Kom igång

Står du i grenen `del1`? Se [Del 1](../delar/del1.md), steg 1. Skapa sedan uppgiftens mapp och fil i ditt repo i cs50.dev:

```
cd
cd prog1
mkdir summera
cd summera
code summera.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv:

```
python3 summera.py
```

## Testa

När programmet fungerar, stå kvar i mappen `summera` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/summera
```

## Spara till GitHub

När allt är grönt:

```
cd
cd prog1
git add .
git commit -m "summera klar"
git push -u origin del1
```

Gå sedan tillbaka till [Del 1](../delar/del1.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
