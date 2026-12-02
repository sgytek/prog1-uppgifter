# ja_nej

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

Läs uppgiften här och skriv koden i cs50.dev (i en annan flik). Skapa mappen och filen i terminalen på cs50.dev:

```
cd
mkdir ja_nej
cd ja_nej
code ja_nej.py
```

Kör ditt program och prova själv:

```
python3 ja_nej.py
```

## Testa

När programmet fungerar, stå kvar i mappen `ja_nej` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/ja_nej
```

Allt grönt? Gå vidare till nästa uppgift. När hela delen är klar lämnar du in, se [Lämna in](../README.md#lämna-in). Mer hjälp finns i [instruktionerna](../README.md).
