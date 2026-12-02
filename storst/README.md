# storst

[← Del 2](../delar/del2.md)

Skriv `storst.py` som läser in två heltal (ett per rad) och skriver ut det största av dem. Är talen lika stora ska programmet skriva `Lika`.

```
$ python3 storst.py
Första talet: 3
Andra talet: 8
8
```

```
$ python3 storst.py
Första talet: 4
Andra talet: 4
Lika
```

Använd `if`, `elif` och `else`. Funktionen `max()` är inte tillåten den här gången!

Fundera: vad skriver ditt program ut för 9 och 10 om du glömmer `int()`? Prova!

## Kom igång

Står du i grenen `del2`? Se [Del 2](../delar/del2.md), steg 1. Skapa sedan uppgiftens mapp och fil i ditt repo i cs50.dev:

```
cd
cd prog1
mkdir storst
cd storst
code storst.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv:

```
python3 storst.py
```

## Testa

När programmet fungerar, stå kvar i mappen `storst` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/storst
```

## Spara till GitHub

När allt är grönt:

```
cd
cd prog1
git add .
git commit -m "storst klar"
git push -u origin del2
```

Gå sedan tillbaka till [Del 2](../delar/del2.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
