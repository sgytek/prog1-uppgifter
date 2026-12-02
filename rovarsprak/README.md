# rövarspråket

Skriv `rovarsprak.py` med en **funktion** `rovarsprak(text)` som returnerar texten på rövarspråket:
varje konsonant dubbleras med ett `o` emellan (`h` → `hoh`). Vokalerna (`a e i o u y å ä ö`), mellanslag och andra tecken lämnas som de är. Versaler behålls (`B` → `BoB`).

```python
rovarsprak("hej")   # "hohejoj"
rovarsprak("Bo")    # "BoBo"
```

Programmet ska också kunna köras och fråga efter en text – men lägg den delen under

```python
if __name__ == "__main__":
    ...
```

så att testerna kan importera din funktion utan att programmet väntar på input.

```
$ python3 rovarsprak.py
Text: hej på dig
hohejoj popå dodigog
```

Tips: gå igenom texten tecken för tecken med en `for`-loop och bygg upp en ny sträng.

## Kom igång

Läs uppgiften här och skriv koden i cs50.dev (i en annan flik). Skapa mappen och filen i terminalen på cs50.dev:

```
cd
mkdir rovarsprak
cd rovarsprak
code rovarsprak.py
```

Kör ditt program och prova själv:

```
python3 rovarsprak.py
```

## Testa

När programmet fungerar, stå kvar i mappen `rovarsprak` och kör:

```
check50 --local sgytek/prog1-uppgifter/main/rovarsprak
```

Allt grönt? Gå vidare till nästa uppgift. När hela delen är klar lämnar du in, se [Lämna in](../README.md#lämna-in). Mer hjälp finns i [instruktionerna](../README.md).
