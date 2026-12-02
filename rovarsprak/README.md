# rövarspråket

[← Del 3](../delar/del3.md)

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
$ python rovarsprak.py
Text: hej på dig
hohejoj popå dodigog
```

Tips: gå igenom texten tecken för tecken med en `for`-loop och bygg upp en ny sträng.

## Gör så här

1. I VS Code: skapa mappen `rovarsprak` i `prog1`, och filen `rovarsprak.py` i den mappen. Namnen måste stämma exakt.
2. Kör programmet med ▶ uppe till höger och prova själv.
3. Spara och testa: commit och push i GitHub Desktop, se [Del 3, steg 3](../delar/del3.md#3-gör-uppgifterna).

Klar när `rovarsprak` är grön under **Actions**. [← Tillbaka till Del 3](../delar/del3.md)
