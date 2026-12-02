# Programmering 1: Python

Välkommen! Här finns kursens Python-uppgifter. **Spara den här sidan som bokmärke.**

## Första gången?

👉 **Börja med [Kom igång](kom-igang.md).** Där skapar du ditt konto, startar din arbetsyta och lär dig hur en uppgift går till. Det görs en gång.

## Kursens delar

Gör delarna i ordning. Varje del har en egen sida med allt du behöver, och en egen inlämning i Google Classroom.

| Del | Innehåll | |
|---|---|---|
| **Del 1** | Variabler och funktioner | 👉 [Öppna Del 1](delar/del1.md) |
| **Del 2** | Villkor | 👉 [Öppna Del 2](delar/del2.md) |
| **Del 3** | Loopar och listor | 👉 [Öppna Del 3](delar/del3.md) |
| Del 4 | Felhantering | *Kommer senare* |
| Del 5 | Bibliotek | *Kommer senare* |
| Del 6 | Testa din kod | *Kommer senare* |
| Del 7 | Filer | *Kommer senare* |

Varje del går till på samma sätt:

1. **Titta på föreläsningen och koda med.**
2. **Gör uppgifterna** i ordning, tills alla är gröna i check50.
3. **Lämna in** delen i Google Classroom.

## Behöver du hjälp?

👉 [Hjälp och vanliga problem](hjalp.md)

---

## För lärare

<details>
<summary>Classroom och nya uppgifter</summary>

**Google Classroom:** skapa en uppgift per del ("Del 1", "Del 2" …) och länka till delens sida, t.ex. `https://github.com/sgytek/prog1-uppgifter/blob/main/delar/del1.md`. Länka startsidan och [Kom igång](kom-igang.md) i ett inlägg i början av kursen.

**Lägga till en uppgift:**

1. Skapa en mapp, t.ex. `medelvarde/`.
2. Lägg till `.cs50.yml` med innehållet:
   ```yaml
   check50:
     checks: __init__.py
   ```
3. Skriv testerna i `__init__.py` (se befintliga uppgifter som mall). Docstringen blir texten eleven ser.
4. Skriv `README.md` för uppgiften med samma upplägg som de andra: vad programmet ska göra, exempelkörningar och avsnitten "Kom igång" och "Testa".
5. Testa lokalt mot en egen lösning innan du pushar:
   ```
   check50 --dev /sökväg/till/prog1-uppgifter/medelvarde
   ```
6. Lägg till uppgiften på delens sida i `delar/` (i uppgiftslistan och i zip-kommandot), commit + push.

Tips: använd `.stdin("...", prompt=False)` så att elever inte underkänns för att de saknar eller har en inmatningsprompt.

</details>

---

Föreläsningar och Notes kommer från [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/) (Harvard University), licensierat under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Uppgifterna i det här repot är egna.
