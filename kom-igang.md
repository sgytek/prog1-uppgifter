# Kom igång

Gör det här en gång, innan du börjar med Del 1. Det tar ungefär 30 minuter. [← Tillbaka till startsidan](README.md)

## Så fungerar det

Du använder tre saker:

| | Vad | Till vad |
|---|---|---|
| 📖 | **De här sidorna** (github.com/sgytek/prog1-uppgifter) | Läsa instruktioner och uppgifter |
| 💻 | **VS Code** på din dator | Skriva och köra din kod |
| 📦 | **Ditt eget repo** på GitHub (`prog1`) | Spara din kod, testa den och lämna in |

Du skriver och kör koden på din egen dator. När du skickar koden till GitHub körs **testerna automatiskt** där, och du ser om din lösning är rätt.

**Några ord du kommer att se:**

| Ord | Betyder |
|---|---|
| **repo** | En mapp med kod som sparas på GitHub, med all historik. |
| **commit** | En sparpunkt: "så här såg koden ut nu". Sparas bara på din dator. |
| **push** | Skicka dina commits från din dator till GitHub. Då körs testerna. |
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

## 4. Installera programmen

Du behöver tre program. Har du redan något av dem kan du hoppa över det.

**Windows:**

1. **Python:** ladda ner från [python.org/downloads](https://www.python.org/downloads/). ⚠️ **Kryssa i "Add python.exe to PATH"** längst ner i första rutan, och klicka sedan **Install Now**.
2. **Git:** ladda ner från [git-scm.com/downloads](https://git-scm.com/downloads). Klicka **Next** på alla frågor, standardvalen fungerar.
3. **VS Code:** ladda ner från [code.visualstudio.com](https://code.visualstudio.com/). Kryssa gärna i **"Add 'Open with Code' action"** under installationen.

**Mac:**

1. **Python:** ladda ner från [python.org/downloads](https://www.python.org/downloads/) och installera.
2. **Git:** öppna programmet **Terminal** och skriv `git --version`. Om datorn frågar om att installera utvecklarverktyg: klicka **Installera** och vänta.
3. **VS Code:** ladda ner från [code.visualstudio.com](https://code.visualstudio.com/) och dra programmet till **Program**. Öppna VS Code, tryck **Cmd + Shift + P**, skriv `shell command` och välj **Shell Command: Install 'code' command in PATH**.

**Sedan, på alla datorer:** öppna VS Code, klicka på **Extensions** (fyra rutor) i menyn till vänster, sök på **Python** och klicka **Install** på tillägget från Microsoft.

## 5. Terminalen i VS Code

Du skriver kommandon i **terminalen**. Öppna den i VS Code via menyn **Terminal → New Terminal**. Den dyker upp längst ner i fönstret.

Kontrollera att allt är installerat. Skriv, en rad i taget, och tryck Enter efter varje:

```
python --version
git --version
```

Båda ska svara med ett versionsnummer. På **Mac** skriver du `python3` i stället för `python`, här och i resten av kursen.

Berätta sedan för git vem du är. Använd samma e-post som på GitHub:

```
git config --global user.name "Ditt Namn"
git config --global user.email "din@epost.se"
```

## 6. Hämta ditt repo till datorn

Skriv i terminalen, en rad i taget. Byt `DITTNAMN` mot ditt GitHub-användarnamn:

```
cd ~
git clone https://github.com/DITTNAMN/prog1
```

Första gången öppnas en webbläsare där du loggar in på GitHub och godkänner. Sedan kommer git ihåg dig.

Öppna nu mappen i VS Code: **File → Open Folder**, välj mappen **prog1** i din hemmapp (`C:\Users\DITTNAMN\prog1` i Windows) och klicka **Välj mapp**. Svara **Yes, I trust the authors** om VS Code frågar.

Du ser `README.md` i fillistan till vänster. Då är ditt repo på plats.

**All kod du skriver i kursen ska ligga i mappen `prog1`.** Öppna alltid den mappen när du startar VS Code. Den finns under **File → Open Recent**.

## 7. VIKTIGT: koda med föreläsaren

Varje del börjar med en föreläsning. **Att bara titta räcker inte.** Du lär dig programmera genom att skriva kod själv, inte genom att se någon annan göra det.

1. Ha föreläsningen i webbläsaren och **VS Code bredvid**.
2. Varje gång föreläsaren skriver kod: **pausa videon och skriv samma kod själv** i VS Code. Skriv den, kopiera den inte.
3. **Kör koden och kontrollera att den fungerar** och ger samma resultat som för föreläsaren. Gör den inte det? Leta efter skillnaden. Det är så du lär dig hitta fel.
4. **Ändra lite och prova igen.** Vad händer om du byter ett värde eller tar bort en rad?

Föreläsaren skriver `python3` i sin terminal. I Windows skriver du `python`.

Din övningskod sparar du också i ditt repo, och den lämnas in tillsammans med uppgifterna. Det tar längre tid än att bara titta, men det är just det som bygger kunskapen.

**Om föreläsningarna:**

- De är på engelska och ganska långa. Dela gärna upp dem på flera tillfällen.
- Slå på undertexter. På YouTube: **Inställningar → Undertexter → Översätt automatiskt → Svenska**.
- Varje föreläsning har en **Notes**-sida: en skriven sammanfattning med all kod. Bra för att repetera. I Chrome och Edge kan du högerklicka och välja **Översätt till svenska**.

## 8. Så gör du en uppgift

Varje uppgiftssida har kommandona färdiga att kopiera. Så här går det till, med uppgiften **hej** som exempel:

1. **Läs uppgiften** på GitHub. Där står vad programmet ska göra och hur en körning ska se ut.

2. **Skapa en mapp för uppgiften i ditt repo.** Skriv i terminalen i VS Code:

   ```
   cd ~/prog1
   mkdir hej
   cd hej
   ```

   Mappen måste heta exakt som uppgiften, annars hittar testerna den inte.

3. **Skapa filen:**

   ```
   code hej.py
   ```

   Filen öppnas i VS Code. Skriv din kod där och spara med **Ctrl + S** (Mac: **Cmd + S**).

4. **Kör ditt program och prova själv:**

   ```
   python hej.py
   ```

   Prova flera olika inmatningar. Jämför med exemplet i uppgiften: stämmer varje tecken?

5. **Spara en commit** när något fungerar, och gärna ofta:

   ```
   git add -A
   git commit -m "hej: frågar efter namn"
   ```

   `git add -A` tar med alla ändringar i hela repot, oavsett vilken mapp du står i.

6. **Pusha för att testa.** När du tycker att uppgiften är klar skickar du den till GitHub. Grenen heter som delen du jobbar med, här `del1`:

   ```
   git push -u origin del1
   ```

7. **Titta på testresultatet.** Gå till ditt repo på `github.com/DITTNAMN/prog1` och klicka på fliken **Actions**. Överst ligger din senaste push. Efter ungefär en minut får den en grön bock ✓ eller ett rött kryss ✗. Klicka på den för att se resultatet för varje uppgift:

   - ✅ = testet går igenom.
   - ❌ = något är fel. Klicka på **tester** till vänster och öppna steget **Kör testerna**. Där står vad testet väntade sig och vad ditt program skrev ut.
   - ⏸️ = testet kördes inte, eftersom ett tidigare test misslyckades. Rätta det röda först.

8. **Rött? Rätta koden, kör den själv igen, och gör om steg 5–7.** Det är helt normalt att behöva göra det flera gånger!

Tips: tryck **pil upp** i terminalen för att få tillbaka ett kommando du redan har skrivit.

## Klart!

👉 **Gå vidare till [Del 1](delar/del1.md).**
