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
$ python betyg.py
Poäng: 83
B
```

```
$ python betyg.py
Poäng: 105
Ogiltig poäng
```

Tänk extra på gränserna: vad ska exakt 50 ge?

## Gör så här

1. I VS Code: skapa mappen `betyg` i `prog1`, och filen `betyg.py` i den mappen. Namnen måste stämma exakt.
2. Kör programmet med ▶ uppe till höger och prova själv.
3. Spara och testa: commit och push i GitHub Desktop, se [Del 2, steg 3](../delar/del2.md#3-gör-uppgifterna).

Klar när `betyg` är grön under **Actions**. [← Tillbaka till Del 2](../delar/del2.md)
