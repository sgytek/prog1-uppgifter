# Kom igång

Gör det här en gång, innan du börjar med Del 1. Det tar ungefär 20 minuter. [← Tillbaka till startsidan](README.md)

## Så fungerar det

Du använder tre saker:

| | Vad | Till vad |
|---|---|---|
| 📖 | **De här sidorna** (github.com/sgytek/prog1-uppgifter) | Läsa instruktioner och uppgifter |
| 💻 | **cs50.dev** | Skriva, köra och testa din kod |
| 📦 | **Ditt eget repo** på GitHub (`prog1`) | Spara din kod och lämna in den |

Ha dem i varsin flik i webbläsaren.

**Några ord du kommer att se:**

| Ord | Betyder |
|---|---|
| **repo** | En mapp med kod som sparas på GitHub, med all historik. |
| **commit** | En sparpunkt: "så här såg koden ut nu". |
| **push** | Skicka dina commits från cs50.dev till GitHub. |
| **branch** (gren) | En egen arbetskopia av koden. Du gör varje del i en egen gren. |
| **pull request** | En förfrågan om att få in en gren i huvudkoden. Det är så du lämnar in, och där ger läraren feedback. |

## 1. Skaffa ett GitHub-konto

Har du inget? Skapa ett gratis på [github.com/signup](https://github.com/signup). Använd en e-postadress du kommer åt och ett användarnamn du inte skäms för. Läraren kommer att se det.

## 2. Skapa ditt repo

1. Gå till **[github.com/sgytek/prog1-mall](https://github.com/sgytek/prog1-mall)**.
2. Klicka på den gröna knappen **Use this template** → **Create a new repository**.
3. Fyll i:
   - **Repository name:** `prog1`
   - Välj **Private**
4. Klicka **Create repository**.

Nu har du ett eget repo på `github.com/DITTNAMN/prog1`.

## 3. Bjud in läraren

Läraren behöver kunna se din kod och ge feedback.

1. I ditt repo: klicka på **Settings** (kugghjulet högst upp).
2. Klicka på **Collaborators** i menyn till vänster. Du kan behöva skriva ditt lösenord.
3. Klicka **Add people**, skriv **`mg-edu`** och klicka **Add mg-edu to this repository**.

## 4. Starta cs50.dev

1. **Öppna [cs50.dev](https://cs50.dev) i en ny flik** och klicka på **Log in**. Logga in med GitHub och godkänn det som efterfrågas.
2. **Vänta medan din arbetsyta startar.** Första gången kan det ta några minuter. Sedan ser du ett fönster med tre delar:
   - **Till vänster:** dina filer och mappar.
   - **I mitten:** här skriver du kod.
   - **Längst ner:** **terminalen**. Här skriver du kommandon, och den slutar med ett `$`.

## 5. Hämta ditt repo till cs50.dev

Klicka i terminalen och skriv, en rad i taget. Byt `DITTNAMN` mot ditt GitHub-användarnamn:

```
cd
git clone https://github.com/DITTNAMN/prog1
cd prog1
ls
```

Ser du `README.md`? Då är ditt repo på plats. Mappen `prog1` syns också i fillistan till vänster.

**All kod du skriver i kursen ska ligga i mappen `prog1`.** Då kan du spara den på GitHub.

## 6. VIKTIGT: koda med föreläsaren

Varje del börjar med en föreläsning. **Att bara titta räcker inte.** Du lär dig programmera genom att skriva kod själv, inte genom att se någon annan göra det.

1. Ha föreläsningen i en flik och **cs50.dev i en annan**.
2. Varje gång föreläsaren skriver kod: **pausa videon och skriv samma kod själv** i cs50.dev. Skriv den, kopiera den inte.
3. **Kör koden och kontrollera att den fungerar** och ger samma resultat som för föreläsaren. Gör den inte det? Leta efter skillnaden. Det är så du lär dig hitta fel.
4. **Ändra lite och prova igen.** Vad händer om du byter ett värde eller tar bort en rad?

Din övningskod sparar du också i ditt repo, och den lämnas in tillsammans med uppgifterna. Det tar längre tid än att bara titta, men det är just det som bygger kunskapen.

**Om föreläsningarna:**

- De är på engelska och ganska långa. Dela gärna upp dem på flera tillfällen.
- Slå på undertexter. På YouTube: **Inställningar → Undertexter → Översätt automatiskt → Svenska**.
- Varje föreläsning har en **Notes**-sida: en skriven sammanfattning med all kod. Bra för att repetera. I Chrome och Edge kan du högerklicka och välja **Översätt till svenska**.

## 7. Så gör du en uppgift

Varje uppgiftssida har kommandona längst ner, färdiga att kopiera. Så här går det till, med uppgiften **hej** som exempel:

1. **Läs uppgiften** på GitHub. Där står vad programmet ska göra och hur en körning ska se ut.

2. **Skapa en mapp för uppgiften i ditt repo.** Skriv i terminalen i cs50.dev:

   ```
   cd
   cd prog1
   mkdir hej
   cd hej
   ```

   Nu står det `prog1/hej/ $` i terminalen. Mappen måste heta exakt som uppgiften, annars hittar testerna den inte.

3. **Skapa filen:**

   ```
   code hej.py
   ```

   Filen öppnas i mitten. Skriv din kod där. Den sparas automatiskt.

4. **Kör ditt program och prova själv:**

   ```
   python3 hej.py
   ```

5. **Testa med check50:**

   ```
   check50 --local sgytek/prog1-uppgifter/main/hej
   ```

   - Grön `:)` = testet går igenom.
   - Röd `:(` = något är fel. Läs meddelandet: där står vad testet väntade sig och vad ditt program skrev ut.
   - Gul `:|` = testet kördes inte, eftersom ett tidigare test misslyckades. Rätta det röda först.

   Rätta och kör igen tills allt är grönt. Det är helt normalt att behöva göra det många gånger!

6. **Spara till GitHub:** commit och push. De exakta kommandona finns på varje dels sida.

Tips: tryck **pil upp** i terminalen för att få tillbaka ett kommando du redan har skrivit.

## Klart!

👉 **Gå vidare till [Del 1](delar/del1.md).**
