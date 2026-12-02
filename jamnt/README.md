# jamnt

[← Del 2](../delar/del2.md)

Skriv `jamnt.py` som läser in ett heltal och skriver ut `jämnt` om talet är jämnt och `udda` om det är udda.

```
$ python3 jamnt.py
Skriv ett tal: 7
udda
```

```
$ python3 jamnt.py
Skriv ett tal: 12
jämnt
```

Tips: operatorn `%` ger resten vid division. Vad blir `12 % 2`? Och `7 % 2`?

Fundera: är 0 jämnt? Är -3 udda?

## Kom igång

Står du i grenen `del2`? Se [Del 2](../delar/del2.md), steg 1. Skapa sedan uppgiftens mapp och fil i ditt repo i cs50.dev:

```
cd
cd prog1
mkdir jamnt
cd jamnt
code jamnt.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv:

```
python3 jamnt.py
```

## Testa

När programmet fungerar, stå kvar i mappen `jamnt` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/jamnt
```

## Spara till GitHub

När allt är grönt:

```
cd
cd prog1
git add .
git commit -m "jamnt klar"
git push -u origin del2
```

Gå sedan tillbaka till [Del 2](../delar/del2.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
