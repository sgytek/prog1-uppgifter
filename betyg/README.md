# betyg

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

Läs uppgiften här och skriv koden i cs50.dev (i en annan flik). Skapa mappen och filen i terminalen på cs50.dev:

```
cd
mkdir betyg
cd betyg
code betyg.py
```

Kör ditt program och prova själv:

```
python3 betyg.py
```

## Testa

När programmet fungerar, stå kvar i mappen `betyg` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/betyg
```

Allt grönt? Gå vidare till nästa uppgift. När hela delen är klar lämnar du in, se [Lämna in](../README.md#lämna-in). Mer hjälp finns i [instruktionerna](../README.md).
