# Lärarinstruktioner

[← Startsidan](../README.md) · [Kursplan och vidareutveckling](kursplan.md)

## Översikt

```
sgytek/prog1-uppgifter (det här repot, publikt)
  Uppgiftstexter, tester (check50) och instruktioner. Här utvecklar du.
  tester/: en mapp per uppgift med check50-testerna. Uppgiftstexterna står i README.
  ci/kor_tester.py: skriptet som kör testerna på elevernas kod.
  mall/: innehållet i mallrepot nedan.
  verktyg/: skript för läraren: uppdatera elevrepon, bygga kursfilen, hitta utbyggnader.

sgytek/prog1-mall (publikt mallrepo, "template")
  Det eleverna kopierar en gång. Innehåller en README,
  .github/workflows/check50.yml (testerna) och
  .github/instructions/uppgifter.instructions.md (Copilot som handledare i föreläsningsmapparna) och
  notes/ (CS50P:s anteckningar som Markdown, så att Copilot kan söka i dem).
  Anteckningarna hämtas med verktyg/hamta_anteckningar.py.

ELEV/prog1 (ett privat repo per elev, du är collaborator)
  Elevens kod. Uppgifterna görs direkt i main, i en mapp per föreläsning (lecture0/hello/hello.py …). Varje projektsteg görs i en egen gren (project1, project2, project3) med en pull request.
```

**Så här körs testerna:** när en elev pushar startar GitHub Actions i elevens repo. Den hämtar elevens kod och den **senaste** versionen av det här repot, och kör `ci/kor_tester.py`. Varje mapp i elevens repo med samma namn som en uppgift i `tester/` här, i en föreläsningsmapp (`lecture0/hello`) eller direkt i repot, testas med check50. Resultatet syns som ✓ eller ✗ på commiten (och i pull requesten för projekt), med en sammanfattning per uppgift.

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

- [ ] [Kom igång](../README.md#kom-igång): skapa repo från mallen, bjud in `mg-edu`, klona i GitHub Desktop. Har du flera konton i Desktop: välj testkontot i **Account** i klonrutan.
- [ ] [Föreläsning 0](../README.md#föreläsning-0-variabler-och-funktioner) enligt [Så gör du en föreläsning](../README.md#så-gör-du-en-föreläsning): lös `lecture0/hello`, commit och push till `main` i Desktop.
- [ ] Fliken **Actions** i testrepot visar en körning med grön bock. Klicka på den och kontrollera sammanfattningen. Den första körningen visar också att versionerna av `actions/checkout` och `actions/setup-python` i workflow-filen fungerar.
- [ ] Lägg in ett fel i koden och pusha. Körningen ska bli röd och visa vad som är fel.
- [ ] Kopiera länken till mappen `lecture0` på GitHub och kontrollera att `mg-edu` kan öppna den.
- [ ] [Projektsteg](../README.md#så-gör-du-ett-projektsteg): skapa grenen `project1`, lägg något i `project/`, öppna en pull request och kontrollera att `mg-edu` blir granskare automatiskt.
- [ ] Som `mg-edu`: granska, kommentera och godkänn (se Rättning nedan). Merga som testkontot.

### 3. Google Classroom

- **Välkomstinlägg "Kom igång":** klistra in texten nedan.
- **En uppgift per föreläsning och en per projektsteg,** till exempel "Föreläsning 0" och "Projekt 1". Skriv: "Gör föreläsning 0: https://github.com/sgytek/prog1-uppgifter#föreläsning-0-variabler-och-funktioner. Lämna in länken till din mapp lecture0 på GitHub." För projekten: "Lämna in länken till din pull request." Länken går direkt till rätt ställe i README. Gruppera gärna uppgifterna i Classroom under ett ämne per del (Del 1, Del 2, Del 3, Överkurs).

  | Classroom-uppgift | Länk (efter `https://github.com/sgytek/prog1-uppgifter`) |
  |---|---|
  | Föreläsning 0 | `#föreläsning-0-variabler-och-funktioner` |
  | Föreläsning 1 | `#föreläsning-1-villkor` |
  | Föreläsning 2 | `#föreläsning-2-loopar` |
  | Projekt 1 | `#projekt-1` |
  | Föreläsning 3 | `#föreläsning-3-felhantering` |
  | Föreläsning 4 | `#föreläsning-4-bibliotek` |
  | Projekt 2 | `#projekt-2` |
  | Föreläsning 5 | `#föreläsning-5-testa-din-kod` |
  | Föreläsning 6 | `#föreläsning-6-filer` |
  | Projekt 3 | `#projekt-3` |
  | Föreläsning 7–9 (överkurs) | `#föreläsning-7-reguljära-uttryck`, `#föreläsning-8-objektorienterad-programmering`, `#föreläsning-9-mer-python` |

Text till välkomstinlägget (Classroom visar inte markdown, så den är skriven som vanlig text):

```
Kom igång med GitHub (gör en gång, före föreläsning 0)

1. Skapa ditt repo: gå till https://github.com/sgytek/prog1-mall och klicka
   "Use this template" → "Create a new repository". Namn: prog1. Välj Private.
2. Bjud in läraren: i ditt repo, Settings → Collaborators → Add people → mg-edu.
3. Hämta repot: i GitHub Desktop, File → Clone repository → prog1 → Clone.
4. Öppna i VS Code: i GitHub Desktop, Repository → Open in Visual Studio Code.

Allt om kursen, delarna och uppgifterna: https://github.com/sgytek/prog1-uppgifter
Spara den sidan som bokmärke.
```

## Vid kursstart

- **Acceptera inbjudningar:** varje elev bjuder in dig som collaborator. Du får ett mejl från GitHub per elev. Klicka **View invitation → Accept invitation**. Inbjudningar gäller i 7 dagar. Har en gått ut får eleven bjuda in igen.
- **Vanliga problem första lektionen:** fel GitHub-konto i GitHub Desktop, kod skriven utanför mappen `prog1`, och fel mappnamn. Lösningarna finns i [Hjälp](hjalp.md).

## Rättning och feedback

### Föreläsningar

Eleven lämnar in länken till sin föreläsningsmapp, till exempel `github.com/elev/prog1/tree/main/lecture0`, i Classroom.

1. **Testerna:** överst i mappen syns senaste commiten med ✓ eller ✗. Klicka på symbolen och sedan **Details** för att se vilka tester som gick igenom.
2. **Koden:** klicka dig in i uppgiftsmapparna och läs filerna.
3. **Feedback:** skriv en privat kommentar i Classroom och sätt betyg eller markera som klar. Ska eleven rätta något, säg det i kommentaren. Länken visar alltid elevens senaste version, så du ser rättelsen när eleven har pushat.

Vill du kommentera en enskild rad går det också: öppna filen, klicka på radnumret och välj **Copy permalink**, och klistra in länken i Classroom-kommentaren.

### Utbyggnader

Elever som vill göra mer av en uppgift bygger vidare i en egen fil bredvid uppgiftens, till exempel `lecture0/einstein/einstein_v2.py`. Testerna kör bara uppgiftens fil, så utbyggnaden påverkar inte ✅ eller ❌. Så här hittar du dem:

```bash
python3 verktyg/hitta_utbyggnader.py
```

Skriptet listar, per elev, alla `.py`-filer i föreläsningsmapparna som inte är en uppgifts testade fil, med storlek (jämfört med uppgiftens fil) och länk på GitHub. Det läser via GitHub och klonar ingenting. Bra underlag för feedback och för de högre betygen.

### Projekt

**Alla pull requests som väntar på dig:** [github.com/pulls/review-requested](https://github.com/pulls/review-requested). Spara den som bokmärke. Du blir granskare automatiskt genom filen `.github/CODEOWNERS` i mallen, så eleverna behöver inte välja dig. Det kräver GitHub Pro, som verifierade elever har via GitHub Education. Saknas en pull request i listan: kontrollera att eleven är verifierad och att du har accepterat inbjudan.

För varje pull request:

1. **Testerna:** längst ner står **All checks have passed** ✓ eller ett rött ✗. Klicka **Details** för att se exakt vilka tester som gick igenom.
2. **Koden:** fliken **Files changed** visar allt eleven har gjort i grenen, även övningskoden från föreläsningen om eleven har committat `scratch.py`.
3. **Kommentera en rad:** håll muspekaren över raden och klicka på det blå **+**. Skriv kommentaren och klicka **Start a review**. Fortsätt med fler rader.
4. **Avsluta granskningen:** klicka **Review changes** (eller **Finish your review**) uppe till höger och välj:
   - **Approve:** godkänt. Eleven mergar själv.
   - **Request changes:** eleven ska rätta. Du får ett mejl när eleven pushar igen, och kan granska en gång till.
   - **Comment:** feedback utan beslut.
5. **Classroom:** sätt betyg eller markera som klar och lämna tillbaka.

Tips: kontrollera också commit-historiken (fliken **Commits**). Många små commits efter hand är ett gott tecken. En enda stor commit kan vara värd en fråga.

## Lägga till en uppgift

1. Skapa en mapp i `tester/`, t.ex. `tester/average/`. Namnet blir det mappnamn eleverna måste använda.
2. Lägg till `.cs50.yml`:
   ```yaml
   check50:
     checks: __init__.py
   ```
3. Skriv testerna i `__init__.py` (se befintliga uppgifter som mall). Docstringen blir texten eleven ser: skriv den på svenska, med indata och förväntad utskrift, t.ex. `Ada ger "Hello, Ada!"`. Kod, namn och utskrifter är på engelska. Kör elevens program med `Run` från `tester/_terminal.py`, inte `check50.run`: `Run("python3 hello.py", ["Ada"]).expect_output(r"Hello, Ada!\s*$", "Hello, Ada!").expect_exit(0)`. Då visar ett rött test vad testet skrev in och hela körningen som i terminalen, och elever underkänns inte för sin inmatningsprompt. Ge gärna `help=` med en ledtråd till det vanligaste felet. Uppgifter från före 2026-12-08 godkänner också sina gamla svenska utskrifter (`swedish=` i `expect_output`, och `english_or_swedish` i `yes_no`, där även indata var på svenska), så att lösningar som redan var godkända fortsätter att gå igenom. Nya uppgifter behöver inget sådant.
4. Testa mot en egen lösning innan du pushar:
   ```bash
   cd /sökväg/till/min-losning/average && check50 --dev ~/prog1-uppgifter/tester/average
   ```
   Du kan också köra hela testskriptet som GitHub gör, mot en mapp med lösningar:
   ```bash
   python3 ~/prog1-uppgifter/ci/kor_tester.py ~/prog1-uppgifter /sökväg/till/min-losning
   ```
5. Skriv uppgiftstexten under föreläsningens rubrik **Uppgifter** i [README](../README.md), som en `#####`-rubrik med uppgiftens namn. Ange sökvägen med föreläsningsmappen, t.ex. `lecture3/average/average.py`. Pusha. Den testas automatiskt i elevernas repon från nästa push.

## Lägga till en föreläsning

README är uppdelad i tre delar (`## Del 1: Grunderna` …) och Överkurs. Varje föreläsning är en `###`-rubrik med gren, video och anteckningar, följd av `#### Begrepp` och `#### Uppgifter`. Kopiera en befintlig föreläsning som mall. Varje del slutar med `### Projekt N` och `### Prov`. Uppdatera tabellen under **Så jobbar du i kursen** om du lägger till eller flyttar en föreläsning.

## Uppdatera mallen och elevernas repon

Ett elevrepo är en kopia av mallen från när det skapades. Ändrar du mallen (instruktionen till Copilot, anteckningarna eller workflow-filen) kommer ändringen inte till eleverna av sig själv.

1. **Ändra i `mall/` här och pusha mallen**, eller ändra direkt i [sgytek/prog1-mall](https://github.com/sgytek/prog1-mall) på GitHub. Håll de två lika. Ändrar du på GitHub: kopiera tillbaka till `mall/`.
2. **Provkör** och se vilka elevrepon som skulle få en ändring:
   ```bash
   python3 verktyg/uppdatera_elevrepon.py
   ```
3. **Skicka**, till alla eller till ett repo först:
   ```bash
   python3 verktyg/uppdatera_elevrepon.py --skicka MGArts/prog1
   ```
   ```bash
   python3 verktyg/uppdatera_elevrepon.py --skicka
   ```

Skriptet hittar själv alla repon som heter `prog1` där du är collaborator. Det kopierar bara mallens egna filer (`.github/`, `.vscode/`, `notes/` och `kurs/`), lägger till rader som saknas i elevens `.gitignore`, plus `scratch.py` om eleven inte redan har den, till en ny gren och öppnar en pull request med titeln **Uppdatering från läraren**. Elevens uppgifter, projekt och README rörs inte. Eleven mergar pull requesten, och nya grenar från `main` får sedan uppdateringen. Pull requesten säger också åt eleven att uppdatera en projektgren hen arbetar i just nu: **Branch → Update from main** i GitHub Desktop, och sedan **Push origin**. Det blir inga konflikter, eftersom uppdateringen bara rör mallens filer.

Har eleven inte mergat en tidigare uppdatering stänger skriptet den, med en kommentar, och tar bort grenen. Den nya innehåller allt, så eleven behöver bara merga den senaste. Väntar redan en uppdatering med exakt samma innehåll skapas ingen ny.

Vid varje körning tar skriptet också bort sina gamla `mall-`grenar vars pull request är mergad eller stängd, så att de inte blir liggande i elevernas GitHub Desktop.

Tester och `ci/kor_tester.py` behöver inte skickas ut. De hämtas från det här repot vid varje testkörning.

### Kursfilen och Copilot

Copilot-samtalet är det rekommenderade sättet för eleverna att gå igenom kursen, vid sidan av video och anteckningar. Mallen styr det med tre saker:

- **`.github/copilot-instructions.md`** gäller i alla samtal i elevens repo, oavsett vilken fil som är öppen. Copilot har tre roller: *lärare* (går igenom en föreläsning ur `notes/`, eleven skriver av kodexemplen i `scratch.py`), *handledare* (ledtrådar, frågor och kodexempel i ett annat sammanhang än uppgiften, aldrig lösningen eller kod i elevens filer) och *kursguide* (exakta svar på logistik: nästa uppgift, uppgiftstexten ordagrant med länk till originalet, mappar, filnamn, grenar, pull requests, merge). I `project/` får Copilot skriva kod. Allt Copilot gör som agent återberättar den för eleven: vilka filer och mappar, vilka kommandon och vad eleven ska göra sedan. `.github/instructions/uppgifter.instructions.md` upprepar grundregeln när en fil i en föreläsningsmapp är öppen.
- **`kurs/README.md`:** en kopia av README och [hjälpsidan](hjalp.md) med fulla länkar till GitHub, så att Copilot kan läsa uppgifterna.
- **`.vscode/settings.json`** stänger av Copilots kodförslag medan eleven skriver (inline suggestions och next edit suggestions). Det är en arbetsytsinställning: eleven kan ändra filen, men det syns i commit-historiken.

Kursfilen byggs av `verktyg/bygg_kursfil.py`. Uppdateringsskriptet bygger den själv från README här innan det skickar ut, så **ändrade uppgiftstexter når eleverna när du kör uppdateringsskriptet**. Fram till dess har eleverna den äldre texten. Copilot vet att originalet på GitHub gäller och länkar dit. Kör `python3 verktyg/bygg_kursfil.py` och pusha mallen om du vill att nya elevrepon ska få den senaste texten direkt.

## Felsökning

| Problem | Lösning |
|---|---|
| Eleven hittar inte `prog1` i GitHub Desktop, eller push nekas | Desktop är inloggat med fel GitHub-konto. **File → Options → Accounts**: logga ut och in med kontot som äger repot. |
| Ingen körning under **Actions** i elevens repo | Elevens repo: **Settings → Actions → General → Allow all actions**. Kontrollera också att filen `.github/workflows/check50.yml` finns, alltså att repot skapades från mallen. |
| Körningen säger "Hittade inga uppgiftsmappar" | Eleven har fel mappnamn eller har lagt mapparna för djupt. Uppgiftsmappen ska ligga i en föreläsningsmapp, t.ex. `lecture0/hello`, och heta exakt som uppgiften. |
| Du blir inte granskare automatiskt | Du har inte accepterat elevens inbjudan, eleven saknar GitHub Pro (inte verifierad i GitHub Education), eller repot saknar `.github/CODEOWNERS` (kör uppdateringsskriptet). |
| Eleven har ändrat eller tagit bort `uppgifter.instructions.md` | Copilot slutar vara handledare och kan skriva lösningar. Syns i elevens commit-historik (**History** för filen på GitHub). Be eleven återställa filen. |
| Eleven har ändrat eller tagit bort `check50.yml` | Inga körningar under **Actions**. Syns i filens historik på GitHub. Be eleven återställa filen. |
| Du vill ändra själva workflow-filen | Ändra hellre `ci/kor_tester.py`, eftersom den hämtas från det här repot vid varje körning. Ändringar i `mall/` gäller bara repon som skapas efteråt, om du inte skickar ut dem (se ovan). |
