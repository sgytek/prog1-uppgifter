# Datatyper

[← Startsidan](../README.md)

Varje värde i Python har en **datatyp**. Typen bestämmer vad värdet är och vad man kan göra med det.

| Typ | Namn | Exempel |
|---|---|---|
| `str` | sträng (text) | `"Hej"`, `"42"` |
| `int` | heltal | `42`, `-7`, `0` |
| `float` | flyttal (decimaltal) | `3.14`, `-0.5` |
| `bool` | sanningsvärde | `True`, `False` |
| `list` | lista | `[1, 2, 3]` |
| `dict` | dictionary (uppslagsverk) | `{"namn": "Ada", "alder": 16}` |

```python
print(type("42"))   # <class 'str'>
print(type(42))     # <class 'int'>
print(type(4.2))    # <class 'float'>
```

## Typen avgör vad som händer

```python
print("4" + "2")    # 42  (strängar sätts ihop)
print(4 + 2)        # 6   (tal adderas)
print("4" * 3)      # 444
```

`input()` ger **alltid** en sträng, även om användaren skriver en siffra. Därför behövs **typomvandling**:

```python
tal = input("Tal: ")      # "5", en sträng
tal = int(tal)            # 5, ett heltal
print(tal + 1)            # 6
```

`int("fem")` går inte, och ger ett `ValueError`. Det lär du dig hantera i föreläsning 3.

## Flyttal är inte exakta

```python
print(0.1 + 0.2)          # 0.30000000000000004
print(0.1 + 0.2 == 0.3)   # False!
```

Det är inte ett fel i Python. Datorn lagrar tal binärt, med ettor och nollor. Precis som 1/3 inte kan skrivas exakt med decimaler (0,3333…) kan 0,1 inte skrivas exakt binärt. Felet är litet, men det finns.

Så här hanterar man det:

```python
print(round(0.1 + 0.2, 2))   # 0.3
print(f"{0.1 + 0.2:.2f}")    # 0.30 (två decimaler)
```

**Använd aldrig `float` för pengar** i riktiga program. Räkna i hela ören med `int`, eller använd modulen `decimal`.

## Sant och falskt

Jämförelser ger ett `bool`:

```python
alder = 16
print(alder >= 18)            # False
print(alder > 12 and alder < 20)  # True
```

Det är det som styr `if` och `while` (föreläsning 1 och 2).
