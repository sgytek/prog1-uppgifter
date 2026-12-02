# ja_nej

[← Del 2](../delar/del2.md)

Skriv `ja_nej.py` som frågar `Gillar du Python?` och svarar så här:

| Svar | Utskrift |
|---|---|
| `ja` eller `j` | `Vad kul!` |
| `nej` eller `n` | `Synd!` |
| allt annat | `Svara ja eller nej` |

Programmet ska inte bry sig om stora/små bokstäver eller mellanslag före och efter svaret: `JA`, `Ja` och `  ja  ` räknas också som ja.

```
$ python3 ja_nej.py
Gillar du Python? Ja
Vad kul!
```

```
$ python3 ja_nej.py
Gillar du Python? kanske
Svara ja eller nej
```

Tips: kolla in `.lower()`, `.strip()` och `or`.

Fundera: vad ska `jaha` ge?

## Kom igång

Står du i grenen `del2`? Se [Del 2](../delar/del2.md), steg 1. Skapa sedan uppgiftens mapp och fil i ditt repo i cs50.dev:

```
cd
cd prog1
mkdir ja_nej
cd ja_nej
code ja_nej.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv:

```
python3 ja_nej.py
```

## Testa

När programmet fungerar, stå kvar i mappen `ja_nej` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/ja_nej
```

## Spara till GitHub

När allt är grönt:

```
cd
cd prog1
git add .
git commit -m "ja_nej klar"
git push -u origin del2
```

Gå sedan tillbaka till [Del 2](../delar/del2.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
