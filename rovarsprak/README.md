# rövarspråket

Skriv `rovarsprak.py` med en **funktion** `rovarsprak(text)` som returnerar texten på rövarspråket:
varje konsonant dubbleras med ett `o` emellan (`h` → `hoh`). Vokaler, mellanslag och andra tecken lämnas som de är. Versaler behålls (`B` → `BoB`).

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
