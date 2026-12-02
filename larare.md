# Lärarinstruktioner

[← Startsidan](README.md)

## Översikt

```
sgytek/prog1-uppgifter (det här repot, publikt)
  Uppgiftstexter, tester (check50) och instruktioner. Här utvecklar du.
  ci/kor_tester.py: skriptet som kör testerna på elevernas kod.
  mall/: innehållet i mallrepot nedan.

sgytek/prog1-mall (publikt mallrepo, "template")
  Det eleverna kopierar en gång. Innehåller bara en README och
  .github/workflows/check50.yml.

ELEV/prog1 (ett privat repo per elev, du är collaborator)
  Elevens kod. En gren per del (del1, del2 …) och en pull request per del.
```

**Så här körs testerna:** när en elev pushar startar GitHub Actions i elevens repo. Den hämtar elevens kod och den **senaste** versionen av det här repot, och kör `ci/kor_tester.py`. Varje mapp i elevens repo med samma namn som en uppgift här testas med check50. Resultatet syns som ✓ eller ✗ på commiten och i pull requesten, med en sammanfattning per uppgift.

Du kan alltså lägga till och ändra uppgifter och tester här när som helst. Eleverna behöver aldrig ändra något i sina repon. Byt bara inte namn på uppgifter som eleverna redan har börjat på.

## Engångsinställning

### 1. Skapa mallrepot

Görs en gång. Kör i WSL (kräver att `gh` är inloggat med ett konto som får skapa repon i organisationen `sgytek`):

```bash
cp -r ~/prog1-uppgifter/mall /tmp/prog1-mall
```
```bash
cd /tmp/prog1-mall && git init -b main && git add . && git commit -m "Mall för elevrepon"
```
```bash
gh repo create sgytek/prog1-mall --public --source=. --push
```
```bash
gh repo edit sgytek/prog1-mall --template
```

Kontrollera att [github.com/sgytek/prog1-mall](https://github.com/sgytek/prog1-mall) har en grön knapp **Use this template**.

### 2. Prova hela flödet med ett testkonto

Gör detta **innan eleverna börjar**. Logga in med ett test-konto i en separat webbläsarprofil och följ elevinstruktionerna:

- [ ] [Kom igång](kom-igang.md): skapa repo från mallen, bjud in `mg-edu`, installera Python, Git och VS Code, `git clone`. Gör det gärna på en dator av samma sort som eleverna har.
- [ ] **Inloggningen vid `git clone`/`git push`.** Git ska öppna webbläsaren och logga in mot GitHub. Har datorn redan en annan GitHub-inloggning sparad (till exempel din egen), se Felsökning nedan.
- [ ] [Del 1](delar/del1.md): skapa grenen, lös `hej`, `git add`/`commit`/`push`.
- [ ] Fliken **Actions** i testrepot visar en körning med grön bock. Klicka på den och kontrollera sammanfattningen. Den första körningen visar också att versionerna av `actions/checkout` och `actions/setup-python` i workflow-filen fungerar.
- [ ] Lägg in ett fel i koden och pusha. Körningen ska bli röd och visa vad som är fel.
- [ ] Öppna en pull request och begär granskning av `mg-edu`.
- [ ] Som `mg-edu`: granska, kommentera och godkänn (se Rättning nedan). Merga som testkontot.

### 3. Google Classroom

- **Välkomstinlägg:** länka till startsidan, `https://github.com/sgytek/prog1-uppgifter`, och be eleverna göra [Kom igång](kom-igang.md).
- **En uppgift per del,** till exempel "Del 1". Länka till delens sida, `https://github.com/sgytek/prog1-uppgifter/blob/main/delar/del1.md`. Skriv: "Lämna in länken till din pull request."

## Vid kursstart

- **Acceptera inbjudningar:** varje elev bjuder in dig som collaborator. Du får ett mejl från GitHub per elev. Klicka **View invitation → Accept invitation**. Inbjudningar gäller i 7 dagar. Har en gått ut får eleven bjuda in igen.
- **Vanliga problem första lektionen:** fel kontonamn i `git clone`, kod skriven utanför mappen `prog1`, och git som frågar efter namn och e-post. Lösningarna finns i [Hjälp](hjalp.md).

## Rättning och feedback

**Alla pull requests som väntar på dig:** [github.com/pulls/review-requested](https://github.com/pulls/review-requested). Spara den som bokmärke.

För varje pull request:

1. **Testerna:** längst ner står **All checks have passed** ✓ eller ett rött ✗. Klicka **Details** för att se exakt vilka tester som gick igenom.
2. **Koden:** fliken **Files changed** visar allt eleven har gjort i delen, även övningskoden från föreläsningen (mappen `forelasningN`).
3. **Kommentera en rad:** håll muspekaren över raden och klicka på det blå **+**. Skriv kommentaren och klicka **Start a review**. Fortsätt med fler rader.
4. **Avsluta granskningen:** klicka **Review changes** (eller **Finish your review**) uppe till höger och välj:
   - **Approve:** delen är godkänd. Eleven mergar själv.
   - **Request changes:** eleven ska rätta. Du får ett mejl när eleven pushar igen, och kan granska en gång till.
   - **Comment:** feedback utan beslut.
5. **Classroom:** sätt betyg eller markera som klar och lämna tillbaka.

Tips: kontrollera också commit-historiken (fliken **Commits**). Många små commits efter hand är ett gott tecken. En enda stor commit kan vara värd en fråga.

## Lägga till en uppgift

1. Skapa en mapp, t.ex. `medelvarde/`. Namnet blir det mappnamn eleverna måste använda.
2. Lägg till `.cs50.yml`:
   ```yaml
   check50:
     checks: __init__.py
   ```
3. Skriv testerna i `__init__.py` (se befintliga uppgifter som mall). Docstringen blir texten eleven ser. Använd `.stdin("...", prompt=False)` så att elever inte underkänns för sin inmatningsprompt.
4. Skriv `README.md` för uppgiften. Kopiera en befintlig och behåll avsnitten "Kom igång" och "Testa på GitHub". Byt uppgiftens namn överallt och ange rätt del i `git push -u origin delN`.
5. Testa mot en egen lösning innan du pushar:
   ```bash
   cd /sökväg/till/min-losning/medelvarde && check50 --dev ~/prog1-uppgifter/medelvarde
   ```
   Du kan också köra hela testskriptet som GitHub gör, mot en mapp med lösningar:
   ```bash
   python3 ~/prog1-uppgifter/ci/kor_tester.py ~/prog1-uppgifter /sökväg/till/min-losning
   ```
6. Lägg till uppgiften på delens sida i `delar/` och pusha. Den testas automatiskt i elevernas repon från nästa push.

## Lägga till en ny del

Kopiera `delar/del3.md` till `delar/del4.md` och ändra delens nummer, föreläsningen (`weeks/N` och `notes/N`), uppgifterna, grenen (`del4`) och checklistan. Länka den sedan från startsidan och från föregående dels sista rad.

## Felsökning

| Problem | Lösning |
|---|---|
| `git push` ger `403`, `Permission denied` eller `Repository not found` | Oftast är datorn inloggad med ett annat GitHub-konto än det som äger repot, t.ex. på en delad dator. Windows: öppna **Autentiseringshanteraren → Windows-autentiseringsuppgifter**, ta bort `git:https://github.com` och pusha igen, då öppnas inloggningen på nytt. Mac: ta bort `github.com` i **Nyckelhanterare**. Kontrollera också att adressen i `git remote -v` har elevens användarnamn. |
| `python` öppnar Microsoft Store | Python installerades utan **Add python.exe to PATH**. Installera om med krysset, eller stäng av **Inställningar → Appar → Avancerade appinställningar → Alias för appkörning → python.exe**. |
| Ingen körning under **Actions** i elevens repo | Elevens repo: **Settings → Actions → General → Allow all actions**. Kontrollera också att filen `.github/workflows/check50.yml` finns, alltså att repot skapades från mallen. |
| Körningen säger "Hittade inga uppgiftsmappar" | Eleven har fel mappnamn eller har lagt mapparna i en undermapp. Mapparna ska ligga direkt i repot och heta exakt som uppgifterna. |
| Du kan inte väljas som reviewer | Du har inte accepterat elevens inbjudan än. |
| Eleven har ändrat eller tagit bort `check50.yml` | Syns under **Files changed** i pull requesten. Be eleven återställa filen. |
| Du vill ändra själva workflow-filen | Ändra hellre `ci/kor_tester.py`, eftersom den hämtas från det här repot vid varje körning. Ändringar i `mall/` gäller bara repon som skapas efteråt. |
