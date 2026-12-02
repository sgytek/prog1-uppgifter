# betyg

[← Del 2](../delar/del2.md)

Skriv `betyg.py` som läser in en poäng (0–100) och skriver ut betyget.

| Poäng | Betyg |
|---|---|
| 90–100 | A |
| 80–89 | B |
| 70–79 | C |
| 60–69 | D |
| 50–59 | E |
| 0–49 | F |

Är poängen mindre än 0 eller större än 100 ska programmet skriva `Ogiltig poäng`.

```
$ python3 betyg.py
Poäng: 83
B
```

```
$ python3 betyg.py
Poäng: 105
Ogiltig poäng
```

Tänk extra på gränserna: vad ska exakt 50 ge?

## Kom igång

Står du i grenen `del2`? Se [Del 2](../delar/del2.md), steg 1. Skapa sedan uppgiftens mapp och fil i ditt repo i cs50.dev:

```
cd
cd prog1
mkdir betyg
cd betyg
code betyg.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv:

```
python3 betyg.py
```

## Testa

När programmet fungerar, stå kvar i mappen `betyg` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/betyg
```

## Spara till GitHub

När allt är grönt:

```
cd
cd prog1
git add .
git commit -m "betyg klar"
git push -u origin del2
```

Gå sedan tillbaka till [Del 2](../delar/del2.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
