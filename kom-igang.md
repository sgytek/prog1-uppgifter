# Kom igång

Läs den här sidan en gång, innan du börjar med Del 1. [← Tillbaka till startsidan](README.md)

## Två flikar

Du jobbar med **två flikar** i webbläsaren:

- **GitHub (de här sidorna).** Här läser du instruktioner och uppgifter. Uppgifterna finns bara här, inte i cs50.dev.
- **cs50.dev.** Här skriver, kör och testar du din kod.

## 1. Skaffa konto och starta din arbetsyta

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

## 2. VIKTIGT: koda med föreläsaren

Varje del börjar med en föreläsning. **Att bara titta räcker inte.** Du lär dig programmera genom att skriva kod själv, inte genom att se någon annan göra det.

1. Ha föreläsningen i en flik och **cs50.dev i en annan**.
2. Varje gång föreläsaren skriver kod: **pausa videon och skriv samma kod själv** i cs50.dev. Skriv den, kopiera den inte.
3. **Kör koden och kontrollera att den fungerar** och ger samma resultat som för föreläsaren. Gör den inte det? Leta efter skillnaden. Det är så du lär dig hitta fel.
4. **Ändra lite och prova igen.** Vad händer om du byter ett värde eller tar bort en rad?

Det tar längre tid än att bara titta, men det är just det som bygger kunskapen. Uppgifterna blir mycket lättare efteråt.

**Om föreläsningarna:**

- De är på engelska och ganska långa. Dela gärna upp dem på flera tillfällen.
- Slå på undertexter. På YouTube: **Inställningar → Undertexter → Översätt automatiskt → Svenska**.
- Varje föreläsning har en **Notes**-sida: en skriven sammanfattning med all kod. Bra för att repetera eller slå upp något du missade. I Chrome och Edge kan du högerklicka och välja **Översätt till svenska**.

## 3. Så gör du en uppgift

Varje uppgiftssida har kommandona längst ner, färdiga att kopiera. Så här går det till, med uppgiften **hej** som exempel:

1. **Läs uppgiften i GitHub-fliken.** Där står vad programmet ska göra och hur en körning ska se ut.

2. **Skapa en mapp för uppgiften i cs50.dev.** Skriv i terminalen, en rad i taget, och tryck Enter efter varje:

   ```
   cd
   mkdir hej
   cd hej
   ```

   `cd` tar dig till din startmapp. `mkdir hej` skapar mappen `hej`. `cd hej` går in i den. Nu står det `hej/ $` i terminalen.

3. **Skapa filen:**

   ```
   code hej.py
   ```

   Filen öppnas i mitten. Filnamnet måste vara exakt det som står i uppgiften. Skriv din kod där. Den sparas automatiskt.

4. **Kör ditt program och prova själv:**

   ```
   python3 hej.py
   ```

   Jämför med exemplet i uppgiften. Prova också med andra värden.

5. **Testa med check50:**

   ```
   check50 --local sgytek/prog1-uppgifter/main/hej
   ```

   - Grön `:)` = testet går igenom.
   - Röd `:(` = något är fel. Läs meddelandet: där står vad testet väntade sig och vad ditt program skrev ut.
   - Gul `:|` = testet kördes inte, eftersom ett tidigare test misslyckades. Rätta det röda först.

   Rätta och kör igen tills allt är grönt. Det är helt normalt att behöva göra det många gånger!

   Tips: tryck **pil upp** i terminalen för att få tillbaka ett kommando du redan har skrivit.

## Klart!

👉 **Gå vidare till [Del 1](delar/del1.md).**
