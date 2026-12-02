# hej

[← Del 1](../delar/del1.md)

Skriv `hej.py` som frågar efter ett namn och hälsar.

```
$ python3 hej.py
Vad heter du? Ada
Hej, Ada!
```

Exakt format: `Hej, NAMN!` (kommatecken och utropstecken). Prompten får se ut hur du vill.

## Kom igång

Står du i grenen `del1`? Se [Del 1](../delar/del1.md), steg 1. Skapa sedan uppgiftens mapp och fil i ditt repo i cs50.dev:

```
cd
cd prog1
mkdir hej
cd hej
code hej.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv:

```
python3 hej.py
```

## Testa

När programmet fungerar, stå kvar i mappen `hej` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/hej
```

## Spara till GitHub

När allt är grönt:

```
cd
cd prog1
git add .
git commit -m "hej klar"
git push -u origin del1
```

Gå sedan tillbaka till [Del 1](../delar/del1.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
