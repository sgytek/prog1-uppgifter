# Programmering 1: Python-uppgifter

Välkommen! Här finns allt du behöver för kursens Python-uppgifter. Läs den här sidan uppifrån och ner första gången.

**Spara den här sidan som bokmärke.** Hit kommer du tillbaka varje gång du ska jobba.

## Så fungerar det

Kursen är uppdelad i tre delar. Varje del går till så här:

1. **Titta på delens föreläsning** (en video från Harvards kurs CS50P). Gör det först, innan uppgifterna.
2. **Gör delens uppgifter** i ordning. Du skriver koden på webbsidan **cs50.dev** och testar den med programmet **check50**, som direkt visar om din lösning är rätt.
3. **Lämna in** varje uppgift i Google Classroom när alla tester är gröna.

Du jobbar med **två flikar** i webbläsaren:

- **Den här sidan på GitHub.** Här läser du instruktioner och uppgifter. Uppgifterna finns bara här, inte i cs50.dev.
- **cs50.dev.** Här skriver, kör och testar du din kod.

## Kursens delar

| Del | Titta först | Uppgifter, i ordning |
|---|---|---|
| 1. Variabler och inmatning | [Föreläsning 0: Functions, Variables](https://cs50.harvard.edu/python/weeks/0/) | [hej](hej/README.md), [summera](summera/README.md) |
| 2. Villkor | [Föreläsning 1: Conditionals](https://cs50.harvard.edu/python/weeks/1/) | [jamnt](jamnt/README.md), [storst](storst/README.md), [ja_nej](ja_nej/README.md), [betyg](betyg/README.md) |
| 3. Loopar | [Föreläsning 2: Loops](https://cs50.harvard.edu/python/weeks/2/) | [rovarsprak](rovarsprak/README.md) |

**Om föreläsningarna:**

- De är på engelska och ganska långa. Du får gärna pausa, spola tillbaka och titta i flera omgångar.
- Slå på undertexter. På YouTube kan du välja **Inställningar → Undertexter → Översätt automatiskt → Svenska**.
- Föreläsaren skriver kod medan han pratar. Det lär du dig mest av om du skriver samma kod själv i cs50.dev samtidigt.
- På föreläsningens sida finns också **Notes**, en skriven sammanfattning. Bra att läsa i efterhand.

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

6. **Lämna in.** Se nästa avsnitt.

## Lämna in

Lämna in varje uppgift för sig, i uppgiftens inlämning i Google Classroom. Lämna in så snart allt är grönt.

1. **Ta en skärmdump** av check50-resultatet där alla rader syns. På Windows trycker du **Windows + Shift + S**, på Mac **Cmd + Shift + 4** och på Chromebook **Ctrl + Shift + Visa fönster**.
2. **Ladda ner din kodfil.** I cs50.dev: högerklicka på filen (t.ex. `hej.py`) i fillistan till vänster och välj **Download**.
3. **Öppna uppgiften i Google Classroom.** Klicka på **Lägg till eller skapa → Fil** och bifoga **både** skärmdumpen och `.py`-filen.
4. **Klicka på Lämna in.**

Allt är inte grönt, men du har kört fast? Lämna in det du har ändå, och skriv en kommentar om var du fastnade.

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
