# Programmering 1: Python-uppgifter

Välkommen! Här finns allt du behöver för kursens Python-uppgifter. Läs den här sidan uppifrån och ner första gången.

**Spara den här sidan som bokmärke.** Hit kommer du tillbaka varje gång du ska jobba.

## Så fungerar det

Kursen är uppdelad i **delar**. Varje del hör till en föreläsning och går till så här:

1. **Titta på delens föreläsning och koda med** (se nedan). Gör det först, innan uppgifterna.
2. **Gör delens uppgifter** i ordning. Du skriver koden på webbsidan **cs50.dev** och testar den med programmet **check50**, som direkt visar om din lösning är rätt.
3. **Lämna in** när alla uppgifter i delen är gröna.

Du jobbar med **två flikar** i webbläsaren:

- **Den här sidan på GitHub.** Här läser du instruktioner och uppgifter. Uppgifterna finns bara här, inte i cs50.dev.
- **cs50.dev.** Här skriver, kör och testar du din kod.

## ⚠️ VIKTIGT: koda med föreläsaren

**Att bara titta på föreläsningen räcker inte.** Du lär dig programmera genom att skriva kod själv, inte genom att se någon annan göra det.

Så här gör du:

1. Ha föreläsningen i en flik och **cs50.dev i en annan**.
2. Varje gång föreläsaren skriver kod: **pausa videon och skriv samma kod själv** i cs50.dev. Skriv den, kopiera den inte.
3. **Kör koden och kontrollera att den fungerar** och ger samma resultat som för föreläsaren. Gör den inte det? Leta efter skillnaden. Det är så du lär dig hitta fel.
4. **Ändra lite och prova igen.** Vad händer om du byter ett värde eller tar bort en rad? Att experimentera är det bästa sättet att förstå.

Skapa en mapp per föreläsning för din övningskod, till exempel:

```
cd
mkdir forelasning0
cd forelasning0
```

Det tar längre tid än att bara titta, men det är just det som bygger kunskapen. Uppgifterna blir mycket lättare efteråt.

## Kursens delar

| Del | Titta och koda med | Läs (sammanfattning) | Uppgifter, i ordning |
|---|---|---|---|
| 1. Variabler och funktioner | [Föreläsning 0: Functions, Variables](https://cs50.harvard.edu/python/weeks/0/) | [Notes 0](https://cs50.harvard.edu/python/notes/0/) | [hej](hej/README.md), [summera](summera/README.md) |
| 2. Villkor | [Föreläsning 1: Conditionals](https://cs50.harvard.edu/python/weeks/1/) | [Notes 1](https://cs50.harvard.edu/python/notes/1/) | [jamnt](jamnt/README.md), [storst](storst/README.md), [ja_nej](ja_nej/README.md), [betyg](betyg/README.md) |
| 3. Loopar och listor | [Föreläsning 2: Loops](https://cs50.harvard.edu/python/weeks/2/) | [Notes 2](https://cs50.harvard.edu/python/notes/2/) | [rovarsprak](rovarsprak/README.md) |
| 4. Felhantering | [Föreläsning 3: Exceptions](https://cs50.harvard.edu/python/weeks/3/) | [Notes 3](https://cs50.harvard.edu/python/notes/3/) | *Kommer snart* |
| 5. Bibliotek | [Föreläsning 4: Libraries](https://cs50.harvard.edu/python/weeks/4/) | [Notes 4](https://cs50.harvard.edu/python/notes/4/) | *Kommer snart* |
| 6. Testa din kod | [Föreläsning 5: Unit Tests](https://cs50.harvard.edu/python/weeks/5/) | [Notes 5](https://cs50.harvard.edu/python/notes/5/) | *Kommer snart* |
| 7. Filer | [Föreläsning 6: File I/O](https://cs50.harvard.edu/python/weeks/6/) | [Notes 6](https://cs50.harvard.edu/python/notes/6/) | *Kommer snart* |

**Om föreläsningarna:**

- De är på engelska och ganska långa. Dela gärna upp dem på flera tillfällen, och pausa och spola tillbaka så mycket du behöver.
- Slå på undertexter. På YouTube kan du välja **Inställningar → Undertexter → Översätt automatiskt → Svenska**.
- **Notes** är en skriven sammanfattning av föreläsningen med all kod från den. Använd den för att repetera, slå upp något du missade eller hitta tillbaka till ett exempel. I Chrome och Edge kan du högerklicka på sidan och välja **Översätt till svenska**.
- På föreläsningens sida finns också bilderna (Slides) och all källkod (Source Code).

## Innan du börjar (görs en gång)

1. **Skaffa ett GitHub-konto.** Har du inget? Skapa ett gratis på [github.com/signup](https://github.com/signup). Använd en e-postadress du kommer åt och ett användarnamn du inte skäms för. Läraren kan se det.
2. **Öppna [cs50.dev](https://cs50.dev) i en ny flik** och klicka på **Log in**. Logga in med GitHub och godkänn det som efterfrågas.
3. **Vänta medan din arbetsyta startar.** Första gången kan det ta några minuter. Sedan ser du ett fönster med tre delar:
   - **Till vänster:** dina filer och mappar.
   - **I mitten:** här skriver du kod.
   - **Längst ner:** **terminalen**. Här skriver du kommandon, och den slutar med ett `$`.
4. **Prova terminalen.** Klicka i den, skriv följande och tryck Enter:

   ```
   check50 --version
   ```

   Ser du ett versionsnummer? Då är allt klart!

Arbetsytan är din egen. Dina filer finns kvar nästa gång du loggar in på cs50.dev.

## Så gör du en uppgift

Vi använder uppgiften **hej** som exempel. Gör likadant för de andra, men byt `hej` mot uppgiftens namn. Varje uppgiftssida har också sina egna kommandon längst ner, färdiga att kopiera.

1. **Läs uppgiften i GitHub-fliken.** Klicka på uppgiften i tabellen ovan. Där står vad programmet ska göra och hur en körning ska se ut. Låt fliken vara öppen medan du jobbar.

2. **Byt till cs50.dev-fliken och skapa en mapp för uppgiften.** Skriv i terminalen, en rad i taget, och tryck Enter efter varje:

   ```
   cd
   mkdir hej
   cd hej
   ```

   `cd` utan något efter tar dig till din startmapp. `mkdir hej` skapar mappen `hej`. `cd hej` går in i den. Nu står det `hej/ $` i terminalen.

3. **Skapa filen:**

   ```
   code hej.py
   ```

   Filen öppnas i mitten av fönstret. Filnamnet måste vara exakt det som står i uppgiften (små bokstäver, inga å, ä eller ö). Skriv din kod där. Den sparas automatiskt.

4. **Kör ditt program och prova själv:**

   ```
   python3 hej.py
   ```

   Jämför med exemplet i uppgiften. Prova också med andra värden än exemplets, och med konstiga värden. Rätta och kör igen tills du är nöjd.

5. **Testa med check50.** Stå kvar i mappen och skriv:

   ```
   check50 --local sgytek/prog1-uppgifter/main/hej
   ```

   - Grön `:)` = testet går igenom.
   - Röd `:(` = något är fel. Läs meddelandet: där står vad testet skickade in, vad det väntade sig och vad ditt program skrev ut.
   - Gul `:|` = testet kördes inte, eftersom ett tidigare test misslyckades. Rätta det röda först.

   Rätta koden och kör check50 igen tills allt är grönt. Det är helt normalt att behöva göra det många gånger. Det är så man programmerar!

   Tryck **pil upp** i terminalen för att få tillbaka ett kommando du redan har skrivit. Då slipper du skriva det igen.

6. **Nästa uppgift.** När uppgiften är grön går du vidare till nästa uppgift i delen. När **alla** uppgifter i delen är gröna lämnar du in, se nästa avsnitt.

## Lämna in

Du lämnar in **en gång per del**, när alla uppgifter i delen är gröna. I Google Classroom finns en inlämning för varje del: "Del 1", "Del 2" och så vidare.

1. **Packa ihop delens mappar till en zip-fil.** Skriv i terminalen i cs50.dev:

   ```
   cd
   zip -r del1.zip hej summera
   ```

   Byt `del1` mot delens nummer, och skriv namnen på delens uppgifter efter. För del 2 blir det `zip -r del2.zip jamnt storst ja_nej betyg`.

2. **Ladda ner zip-filen.** Högerklicka på `del1.zip` i fillistan till vänster och välj **Download**.
3. **Öppna inlämningen för delen i Google Classroom.** Klicka på **Lägg till eller skapa → Fil** och bifoga zip-filen.
4. **Klicka på Lämna in.**

Läraren kör check50 på det du lämnar in, så du behöver inte ta skärmdumpar.

Har du kört fast på någon uppgift? Lämna in det du har ändå, och skriv en kommentar om var du fastnade.

## Få hjälp

Testa i den här ordningen:

1. **Läs felmeddelandet noga**, både från Python och från check50. Oftast står svaret där.
2. **Kolla tabellen "Vanliga problem"** nedan.
3. **Fråga CS50 Duck**, den AI-handledare som finns inbyggd i cs50.dev. Klicka på ankan i menyraden längst till vänster. Ankan förklarar och ger ledtrådar, men skriver inte lösningen åt dig. Den förstår svenska, men svarar bäst på engelska. Bra frågor att ställa:
   - "Vad betyder det här felmeddelandet?" (klistra in felet)
   - "Varför skriver mitt program ut 910 i stället för 19?" (klistra in din kod)
   - "Förklara vad `%` gör i Python."

   Ankan har inte sett våra uppgifter. Kopiera in uppgiftstexten om den behöver veta vad du ska göra. Kom ihåg: du ska kunna förklara all kod du lämnar in.
4. **Fråga en klasskompis eller läraren.** Prata gärna om hur man tänker, men skriv din egen kod.

### Vanliga problem

| Problem | Lösning |
|---|---|
| `can't open file 'hej.py'` eller `hej.py finns` blir rött | Du står i fel mapp eller filen heter något annat. Skriv `ls` för att se vad som finns där du står, och `cd ~/hej` för att gå till rätt mapp. |
| check50 ber dig logga in eller skicka in koden | Du har glömt `--local`. Skriv kommandot exakt som det står. |
| `No such file or directory` när du kör `cd hej` | Mappen finns inte än, eller så står du redan i den. Skriv `cd` först och försök igen. |
| Programmet står bara still | Det väntar på att du skriver något. Skriv ett värde och tryck Enter. Vill du avbryta: tryck **Ctrl + C**. |
| `NameError`, `SyntaxError`, `IndentationError` | Läs vilken rad felet gäller (`line 3`). Kolla stavning, kolon `:` efter `if`/`else`, och att indraget är rätt. |
| Allt ser rätt ut men testet blir rött | Titta noga på stavning, stora/små bokstäver, mellanslag och skiljetecken i det testet väntade sig. |
| cs50.dev laddar inte | Ladda om sidan. Hjälper inte det, logga ut och in igen. |

---

## För lärare

<details>
<summary>Lägga till en uppgift</summary>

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
6. Lägg till uppgiften i tabellen "Kursens delar", commit + push. Eleverna kan köra den direkt.

Tips: använd `.stdin("...", prompt=False)` så att elever inte underkänns för att de saknar eller har en inmatningsprompt.

</details>

---

Föreläsningar och Notes kommer från [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/) (Harvard University), licensierat under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Uppgifterna i det här repot är egna.
