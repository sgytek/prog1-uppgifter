# Felsökning

[← Startsidan](../README.md)

Alla programmerare skriver fel hela tiden. Skillnaden är att erfarna programmerare är bra på att hitta dem.

## Tre sorters fel

| Fel | När | Exempel |
|---|---|---|
| **Syntaxfel** | Python kan inte ens läsa koden. Programmet startar inte. | `print("Hello"` (parentes saknas) |
| **Exekveringsfel** (runtime error) | Programmet startar men kraschar medan det körs. | `int("five")`, dela med noll |
| **Logiskt fel** | Programmet körs utan fel, men gör fel sak. | `if score > 50` när det skulle vara `>=` |

Logiska fel är svårast, eftersom datorn inte säger något. Det är dem testerna i GitHub Actions hittar.

## Läs felmeddelandet (traceback)

När programmet kraschar skriver Python en **traceback**:

```
Traceback (most recent call last):
  File "divide.py", line 3, in <module>
    print(a / b)
          ~~^~~
ZeroDivisionError: division by zero
```

Läs **nerifrån och upp**:

1. **Sista raden** säger vad som hände: `ZeroDivisionError`, division med noll.
2. **Raden ovanför** visar koden som kraschade.
3. **`line 3`** säger var. Gå dit.

Klistra gärna in felmeddelandet i Copilot Chat och fråga vad det betyder.

## Skriv ut för att se vad som händer

Det enklaste verktyget: lägg till `print` och se vad variablerna faktiskt innehåller.

```python
score = int(input("Score: "))
print("DEBUG score =", score, type(score))
```

Ta bort raderna när felet är hittat.

## Debuggern i VS Code

En **debugger** låter dig köra programmet en rad i taget och se alla variabler.

1. Klicka till vänster om radnumret, så att en röd prick dyker upp. Det är en **brytpunkt** (breakpoint).
2. Tryck **F5** (eller pilen bredvid ▶ → **Python Debugger: Debug Python File**).
3. Programmet stannar vid brytpunkten. Till vänster syns alla variabler och deras värden.
4. **F10** kör nästa rad. **F11** går in i en funktion. **F5** kör vidare till nästa brytpunkt.

Prova på en loop. Se hur variablerna ändras varje varv.

## Förebygg fel

- **Små steg:** skriv lite kod, kör, skriv lite till. Då vet du att felet finns i det du nyss skrev.
- **Tydliga namn:** `number_of_students` är svårare att blanda ihop än `x`.
- **Kontrollera indata:** användare skriver fel. Hantera det med `try`/`except` (föreläsning 3).
- **Testa automatiskt:** tester som körs varje gång hittar fel som smyger sig in senare (föreläsning 5).
- **Commit ofta:** blir det helt fel kan du gå tillbaka till en version som fungerade.

## Gummiankan

Förklara koden, rad för rad, högt för en gummianka (eller en kompis). Ofta hör du själv var det blir fel. Det fungerar också att förklara för Copilot Chat och be den ställa frågor tillbaka.
