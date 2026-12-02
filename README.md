# Prog1-uppgifter med check50

Uppgifter för Programmering 1 med automatiska tester via [check50](https://cs50.readthedocs.io/projects/check50/).

## För elever

1. Öppna [cs50.dev](https://cs50.dev) (logga in med ditt GitHub-konto).
2. Skapa en mapp för uppgiften och skriv din lösning, t.ex. `hej.py`.
3. Stå i mappen och kör:

   ```
   check50 --local ANVANDARNAMN/prog1-uppgifter/main/hej
   ```

   Gröna `:)` = testet går igenom. Röda `:(` = något är fel – läs meddelandet!
4. När allt är grönt: ta en skärmdump och lämna in i Google Classroom tillsammans med länken till ditt repo.

Glöm inte `--local` – utan den försöker check50 skicka koden till CS50:s servrar.

## Uppgifter

| Uppgift | Fil | Övar på |
|---|---|---|
| [hej](hej/README.md) | `hej.py` | input, print, f-strängar |
| [summera](summera/README.md) | `summera.py` | typer, `int()` |
| [betyg](betyg/README.md) | `betyg.py` | villkor, gränsfall |
| [rovarsprak](rovarsprak/README.md) | `rovarsprak.py` | loopar, strängar, funktioner |

## För lärare: lägga till en uppgift

1. Skapa en mapp, t.ex. `medelvarde/`.
2. Lägg till `.cs50.yml` med innehållet:
   ```yaml
   check50:
     checks: __init__.py
   ```
3. Skriv testerna i `__init__.py` (se befintliga uppgifter som mall). Docstringen blir texten eleven ser.
4. Testa lokalt mot en egen lösning innan du pushar:
   ```
   check50 --dev /sökväg/till/prog1-uppgifter/medelvarde
   ```
5. Commit + push. Eleverna kan köra den direkt.

Tips: använd `.stdin("...", prompt=False)` så att elever inte underkänns för att de saknar eller har en inmatningsprompt.
