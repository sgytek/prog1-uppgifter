# Programmering 1: Python

> [!NOTE]
> **Arbetsgången, varje gång**
> 1. **Föreläsning:** öppna `scratch.py` och skriv *"Föreläsning N"* i AI-chatten för att gå igenom föreläsningen. Du kan också titta på videon eller läsa anteckningarna. Fråga AIn om något är otydligt.
> 2. **Uppgifter:** skapa mappar och filer för föreläsningens uppgifter. Gör det själv eller be AIn hjälpa dig.
> 3. **Lös uppgifterna:** prata fritt med AIn, men **skriv all kod själv**.
> 4. **Testa:** gör en **commit** och en **push**, och titta under **Actions** på GitHub. När alla tester för en uppgift är gröna ✅ tar du nästa.
> 5. **Projekt:** när du klarat en hel del (alla dess föreläsningar) är det dags för ditt eget projekt. Där får AIn skriva kod. Sedan börjar du på nästa del.
>
> [Så gör du en föreläsning](#så-gör-du-en-föreläsning) · [Så gör du ett projektsteg](#så-gör-du-ett-projektsteg)

**[Så jobbar du](#så-jobbar-du-i-kursen)** · **[Prata med AIn](#så-pratar-du-med-ain)** · **[Kom igång](#kom-igång)** · **[Så gör du en föreläsning](#så-gör-du-en-föreläsning)** · **[Projektsteg](#så-gör-du-ett-projektsteg)** · **[Del 1](#del-1-grunderna)** · **[Del 2](#del-2-felhantering-och-bibliotek)** · **[Del 3](#del-3-testning-filer-och-webbappen)** · **[Överkurs](#överkurs)** · **[Material](#material)** · **[Hjälp](info/hjalp.md)**

Spara den här sidan som bokmärke. Här finns allt du behöver i kursen.

---

## Så jobbar du i kursen

Kursen har **tre delar**. Varje del består av två eller tre **föreläsningar** med uppgifter, och avslutas med ett **projekt** och ett **prov**.

| I tur och ordning | Innehåll |
|---|---|
| **[Del 1: Grunderna](#del-1-grunderna)** | Föreläsning [0 Variabler och funktioner](#föreläsning-0-variabler-och-funktioner) · [1 Villkor](#föreläsning-1-villkor) · [2 Loopar](#föreläsning-2-loopar) |
| 🛠️ **[Projekt 1](#projekt-1)** + prov | Din egen version av ett program du använder |
| **[Del 2: Felhantering och bibliotek](#del-2-felhantering-och-bibliotek)** | Föreläsning [3 Felhantering](#föreläsning-3-felhantering) · [4 Bibliotek](#föreläsning-4-bibliotek) |
| 🛠️ **[Projekt 2](#projekt-2)** + prov | Gör programmet robust, kör det i Linux |
| **[Del 3: Testning, filer och webbappen](#del-3-testning-filer-och-webbappen)** | Föreläsning [5 Testa din kod](#föreläsning-5-testa-din-kod) · [6 Filer](#föreläsning-6-filer) |
| 🛠️ **[Projekt 3](#projekt-3)** + prov | En webbapp på din egen server |
| *[Överkurs](#överkurs)* | Föreläsning [7 Reguljära uttryck](#föreläsning-7-reguljära-uttryck) · [8 Objektorienterad programmering](#föreläsning-8-objektorienterad-programmering) · [9 Mer Python](#föreläsning-9-mer-python), med valfritt projekt |

- **Jobba i din egen takt.** Att verkligen förstå är viktigare än att hinna långt. Det du lär dig i Del 1 bygger du på resten av kursen. Kör du fast: fråga hellre än att hoppa över.
- **Välj hur du lär dig bäst.** Varje föreläsning kan du gå igenom på tre sätt. Det viktiga är att du **följer med aktivt**: skriv koden själv, kör den och ändra i den.
  - **Samtal med AI (rekommenderas):** öppna Copilot Chat i VS Code i ditt repo och prata med den. Den kan hela kursen: föreläsningarna, uppgifterna och hur du arbetar. Den förklarar, ställer frågor och visar dig vägen, men skriver aldrig koden åt dig. För de flesta är det enklaste sättet. [Så pratar du med AIn](#så-pratar-du-med-ain)
  - **Video:** lär du dig bäst av att se och höra.
  - **Anteckningar:** gillar du att läsa går det ofta snabbare.
- **Del 1–3 är kursen.** Sikta på att hinna dem i lugn och jämn takt.
- **Överkursen** är för dig som vill och hinner. Den är meriterande för de högre betygen, men först när grunden sitter.
- **AI:** vi använder GitHub Copilot. Till föreläsningar och uppgifter **pratar** du med Copilot i chatten om allt, men du **skriver all kod själv**. Kodförslagen medan du skriver är avstängda i ditt repo. I [projektet](material/projekt.md) får Copilot skriva kod, och där redovisar du genom att förklara koden och dina val. [Mer om AI i kursen](material/ai.md)

### Så pratar du med AIn

Öppna chatten i VS Code (**Ctrl + Alt + I**, eller chattikonen högst upp) när ditt repo är öppet. Kontrollera att modellen längst ner i chattrutan är **Copilot Fusion** (inte till exempel MAI Flash, som är för enkel för det här). Skriv som du skulle fråga en lärare. Till exempel:

| Du vill | Fråga |
|---|---|
| Veta var du är | "Vad är min nästa uppgift?" |
| Gå igenom en föreläsning | "Föreläsning 1" · "Fortsätt" (AIn ser i `scratch.py` var du var) |
| Anpassa förklaringen | "Förklara enklare." · "Ge mig mer detaljer." · "Ta det långsammare." · "Det här kan jag, gå vidare." |
| Förstå en uppgift | "Visa uppgiften `faces`." · "Vad menas med att funktionen ska returnera?" |
| Komma igång | "Hur kan jag börja lösa den här uppgiften?" |
| Komma vidare | "Jag har kört fast, ge mig en ledtråd." · "Vad betyder det här felet?" (klistra in det) |
| Fixa det praktiska | "Ligger mina filer rätt?" · "Hur skapar jag grenen för projekt 1?" · "Hur mergar jag min pull request?" |

Om **programmeringen** får du förklaringar, frågor och ledtrådar, aldrig färdig kod: det är du som ska lära dig. Om det **praktiska** (mappar, filnamn, grenar, commit, push, pull request, merge) får du exakta svar, steg för steg. [Mer om AI i kursen](material/ai.md)

### Material

Förklaringar med kodexempel, utöver föreläsningarna. Länkarna finns också under föreläsningarna där de passar.

- [Datorn och Python](material/datorn-och-python.md): tolk, exekveringsmiljö, operativsystem, minne, ettor och nollor
- [Datatyper](material/datatyper.md): sträng, heltal, flyttal och varför `0.1 + 0.2` inte blir `0.3`
- [Problemlösning](material/problemlosning.md): algoritmer, pseudokod och flödesscheman
- [Felsökning](material/felsokning.md): tre sorters fel, läsa en traceback, debuggern
- [Terminalen och Linux](material/terminal-och-linux.md): kommandon, WSL, paket, virtuell miljö, processer
- [Webben och API:er](material/webb-och-api.md): klient och server, HTTP, portar, JSON, FastAPI, Tailwind, tillgänglighet
- [Att programmera med AI](material/ai.md): GitHub Copilot, vad som är tillåtet när, bra frågor
- [Programmering och samhället](material/samhalle-och-etik.md): vem bygger tekniken, etik, licenser, programspråk och trender
- [Projektet](material/projekt.md): ditt eget projekt genom kursen, och din server i WSL

---

## Kom igång

Görs en gång, före Del 1.

1. **Skapa ditt repo:** gå till [github.com/sgytek/prog1-mall](https://github.com/sgytek/prog1-mall) → **Use this template → Create a new repository**. Namn: `prog1`. Välj **Private**.
   - Ett *repo* (repository) är en projektmapp på GitHub som sparar hela historiken över alla ändringar. Mallen (*template*) ger dig ett färdigt repo att börja från.
2. **Bjud in läraren:** i ditt repo, **Settings → Collaborators → Add people** → `mg-edu`.
   - Ditt repo är privat. En *collaborator* får se och kommentera koden, så läraren kan läsa och ge feedback.
3. **Hämta repot:** i GitHub Desktop, **File → Clone repository** → `prog1` → **Clone**.
   - Att *klona* är att hämta en kopia av repot till din dator. Du arbetar i kopian och skickar sedan upp ändringarna till GitHub.
4. **Öppna i VS Code:** i GitHub Desktop, **Repository → Open in Visual Studio Code**.
5. **Välj AI-modell:** öppna chatten (**Ctrl + Alt + I**). Klicka på modellnamnet längst ner i chattrutan och välj **Copilot Fusion**.
   - Copilot Fusion väljer själv en modell som klarar att undervisa och följa kursens instruktioner. Enklare och snabbare modeller, som MAI Flash, missar ofta instruktionerna och ger sämre förklaringar.

---

## Så gör du en föreläsning

Alla föreläsningar görs på samma sätt. Byt `N` mot föreläsningens nummer (0, 1, 2 …).

Uppgifterna gör du direkt i huvudgrenen `main`. Du behöver inte skapa någon gren.

**1. Hämta det senaste** i GitHub Desktop
- **Current branch** → `main` → **Fetch origin** (och **Pull origin** om den visas).
- *Fetch* och *Pull* hämtar det senaste från GitHub, till exempel om du har jobbat på en annan dator eller om läraren har skickat en uppdatering.

**2. Gå igenom föreläsningen och koda med.** Samtal med AI (rekommenderas), video eller anteckningar: välj det som fungerar bäst för dig. Länkarna till video och anteckningar finns under varje föreläsning nedan.

Med AI: öppna chatten (**Ctrl + Alt + I**) och skriv **"Föreläsning N"**. Nästa gång räcker det med **"Fortsätt"**. AIn går igenom föreläsningen i små steg och visar kodexemplen, som du skriver och kör i `scratch.py`. **Låt det senaste exemplet ligga kvar i `scratch.py`.** Det är så AIn vet var du är i föreläsningen när du kommer tillbaka.

AIn anpassar sig efter dig. Säg till om du vill ha det på ett annat sätt, när som helst:
- **"Förklara enklare"** eller **"Ge ett vardagligt exempel"** om det går för fort eller blir för krångligt.
- **"Ge mig mer detaljer"** eller **"Vad händer i datorn när koden körs?"** om du vill förstå djupare.
- **"Ta det långsammare"** eller **"Det här kan jag, gå vidare"** för att ändra takten.

- **Pausa** varje gång det kommer kod. Med AIn: skriv koden den pratar om själv innan du går vidare.
- **Skriv samma kod själv** i VS Code, i filen `scratch.py` i ditt repo (finns den inte: skapa den). Den är ditt anteckningsblock: skriv över koden eller fortsätt nedanför, som du vill, men låt det senaste exemplet ligga kvar. Den testas inte. Skriv koden själv, kopiera den inte.
- **Kör koden!** och se att den fungerar. Gör den inte det? Leta efter skillnaden.
- **Ändra något** och kör igen. Vad händer?

Du lär dig programmera genom att göra det, inte genom att titta på någon annan som gör eller pratar om det. Läs också **Begrepp** under föreläsningen.

**3. Gör uppgifterna.** Varje föreläsning får en **mapp**, och i den har varje uppgift en egen **mapp** med en **Python-fil**. `lecture0/hello/hello.py` betyder: mappen `lecture0`, i den mappen `hello`, och i den filen `hello.py`. Så här ser ditt repo ut efter några föreläsningar:

```
prog1/
├── lecture0/
│   ├── hello/
│   │   └── hello.py
│   └── addition/
│       └── addition.py
├── lecture1/
│   └── even/
│       └── even.py
├── notes/
├── project/
└── scratch.py
```

- **I VS Code:** högerklicka i fillistan till vänster → **New Folder…** → `lecture0` (bara första gången i en föreläsning). Högerklicka på `lecture0` → **New Folder…** → `hello`. Högerklicka sedan på `hello` → **New File…** → `hello.py`.
- **Eller i terminalen** (**Terminal → New Terminal**): `mkdir -p lecture0/hello`, sedan `code lecture0/hello/hello.py`. `-p` skapar båda mapparna på en gång.

Namnen på mappar och filer måste stämma exakt, med små bokstäver, annars hittar testerna inte din kod. Kör programmet med ▶ uppe till höger i VS Code. Eller i terminalen `py hello.py`.

> [!TIP]
> **Valfritt: vill du göra mer?** Uppgiftens fil ska skriva ut exakt det uppgiften visar, inget mer. Vill du bygga ut programmet (en rubrik, färger, fler frågor): kopiera filen till till exempel `einstein_v2.py` i samma mapp och bygg vidare där. Den testas inte, men läraren ser den. Fråga AIn om idéer och användbara paket. [Så hittar och installerar du paket](material/terminal-och-linux.md#hitta-paket)

**Skriv koden på engelska.** Kursen är på svenska, men koden skriver programmerare nästan alltid på engelska: namn på mappar, filer, variabler och funktioner, kommentarer, och det programmet frågar och skriver ut. Till exempel `name`, `total`, `get_number()` och `print("Hello, Ada!")`. Det gör din kod lätt att läsa för alla, och det är så koden ser ut i föreläsningarna. Därför är uppgifterna också på engelska: de heter `hello`, `robber()` och så vidare, och programmen skriver ut till exempel `Hello, Ada!`. Namn och utskrifter som en uppgift kräver skriver du exakt som det står, annars hittar testerna dem inte.
`<name>` i en uppgift betyder: här ska det stå något som ändras, till exempel det användaren skrev in. Skriv inte ut `<` och `>`.

**4. Spara och testa**, varje gång något fungerar
- Dela upp problem i delar, kör koden och verifiera att allt verkar rimligt. När du tror att din kod passerar testerna gör en commit i GitHub Desktop och en push för att se resultat.
- Du kan göra hur många commits och pushes du vill för att korrigera fel i koden.
- GitHub Desktop: skriv vad du gjort i **Summary** → **Commit to main** → **Push origin**.
  - En *commit* sparar en ögonblicksbild av koden med en kort beskrivning. Du kan alltid gå tillbaka till den. *Push* skickar dina commits till GitHub.
- **Repository → View on GitHub** → fliken **Actions**. Efter ungefär en minut: ✅ eller ❌.
  - *GitHub Actions* låter GitHub köra program åt dig när något händer i repot. Här kör det testerna varje gång du pushar. Programmerare använder samma teknik för att testa all ny kod automatiskt (*continuous integration*, CI). Tekniken används också för att lägga ut ny kod på en server eller webbplats så fort den är klar (*continuous deployment*, CD).
- ❌? Klicka på körningen och läs vad som är fel. Rätta och gör om.

**5. Lämna in** när alla tester för föreläsningens uppgifter är ✅ (eller när du har kört fast)
- **Repository → View on GitHub** → klicka på mappen `lectureN` → kopiera adressen i webbläsaren.
- Lämna in länken i Classroom.

**6. Feedback** får du i Classroom. Ska du rätta något: rätta, commit och push igen. Länken visar alltid din senaste version, så du behöver inte lämna in en ny.

Du behöver inte vänta på feedback. Börja på nästa föreläsning medan du väntar.

## Så gör du ett projektsteg

Varje del avslutas med ett steg i ditt eget projekt, enligt **Projekt** sist i delen. Där får Copilot skriva kod, och du redovisar genom att förklara koden och dina val. Se [Projektet](material/projekt.md).

Projektet gör du i en egen **gren** och lämnar in som en **pull request**, så som programmerare arbetar. Byt `N` mot delens nummer (1, 2 eller 3).

**1. Skapa en gren** i GitHub Desktop
- **Current branch** → `main` → **Fetch origin** (och **Pull origin** om den visas).
- **Current branch → New branch** → `projectN` → **Create branch**.
- En *gren* (branch) är en egen version av hela repot. Där kan du arbeta utan att ändra i `main`, huvudgrenen.

**2. Arbeta i mappen `project/`.** Commit och push som vanligt. Nu står det **Commit to projectN**, och första gången heter push-knappen **Publish branch**: den lägger upp grenen på GitHub.
- Vill du göra en uppgift samtidigt: byt till `main` under **Current branch**, och tillbaka till `projectN` när du ska jobba med projektet. Committa innan du byter.

**3. Lämna in**
- GitHub Desktop: **Create Pull Request** → **Create pull request** i webbläsaren.
  - En *pull request* är en begäran om att föra in din grens ändringar i `main`. Där kan läraren läsa koden, kommentera enskilda rader och godkänna. Programmerare granskar varandras kod på samma sätt i arbetslivet.
- Lämna in länken till din pull request i Classroom.

**4. Feedback.** Du får ett mejl när läraren har svarat.
- **Changes requested:** rätta i samma gren, commit och push igen.
- **Approved:** **Merge pull request → Confirm merge**. *Merge* för in grenens ändringar i `main`.
- Byt sedan tillbaka till `main` i GitHub Desktop och klicka **Fetch origin** och **Pull origin**.

## Prov

Varje del avslutas med ett skriftligt prov i en låst miljö. Läraren berättar när.


---

## Del 1: Grunderna

Variabler, villkor och loopar: det som allt annat bygger på. Ta den tid du behöver här.

**Föreläsningar:** [0 Variabler och funktioner](#föreläsning-0-variabler-och-funktioner) · [1 Villkor](#föreläsning-1-villkor) · [2 Loopar](#föreläsning-2-loopar)

### Föreläsning 0: Variabler och funktioner

Mapp: `lecture0/` · 🎬 [Video: Functions, Variables](https://cs50.harvard.edu/python/weeks/0/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/0/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 0"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Källkod:** programmet som text, det du skriver i `.py`-filen.
- **Tolk:** programmet `python`, som läser din kod och kör den rad för rad. [Mer: Datorn och Python](material/datorn-och-python.md)
- **Variabel:** ett namn på ett värde i datorns minne, t.ex. `name = "Ada"`.
- **Datatyp:** vilken sorts värde det är: text (`str`), heltal (`int`), decimaltal (`float`). [Mer: Datatyper](material/datatyper.md)
- **Funktion:** en namngiven bit kod som gör något, t.ex. `print()`. Det du skickar in kallas **argument**, det som kommer tillbaka **returvärde**.

#### Uppgifter

##### hello

Skriv `lecture0/hello/hello.py` som frågar efter ett namn och hälsar.

```
What's your name? Ada
Hello, Ada!
```

Programmet ska skriva ut exakt `Hello, <name>!`, med mellanslag efter kommatecknet och utropstecken sist. Frågan får se ut hur du vill.

##### addition

Skriv `lecture0/addition/addition.py` som läser in två heltal (ett per rad) och skriver ut summan.

```
First number: 2
Second number: 3
5
```

Fundera: vad händer om du glömmer `int()`? Prova!

##### einstein

*Efter CS50P:s [Einstein](https://cs50.harvard.edu/python/psets/0/einstein/).*

Einsteins formel E = mc² säger hur mycket energi (E, i joule) som finns i en massa (m, i kilogram). c är ljusets hastighet, ungefär 300000000 meter per sekund.

Skriv `lecture0/einstein/einstein.py` som läser in en massa i kilogram (ett heltal) och skriver ut energin i joule som ett heltal.

```
Mass (kg): 1
90000000000000000
```

Tips: `**` betyder "upphöjt till". Vad blir `3 ** 2`? Fundera: vad händer om du använder `float()` i stället för `int()`?

##### faces

*Efter CS50P:s [Making Faces](https://cs50.harvard.edu/python/psets/0/faces/).*

Skriv `lecture0/faces/faces.py` som läser in en rad text och skriver ut den med `:)` ersatt av 🙂 och `:(` ersatt av 🙁. Allt annat ska vara som förut.

```
Text: Hello :) Goodbye :(
Hello 🙂 Goodbye 🙁
```

Dela upp koden i två **funktioner**, som i föreläsningen:

- `convert(text)` tar emot texten och **returnerar** den med ansiktena utbytta.
- `main()` frågar efter texten, anropar `convert` och skriver ut resultatet.

Anropa `main()` sist i filen. Tips: strängar har metoden `.replace()`. Emojierna kan du kopiera härifrån.

---

### Föreläsning 1: Villkor

Mapp: `lecture1/` · 🎬 [Video: Conditionals](https://cs50.harvard.edu/python/weeks/1/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/1/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 1"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Sanningsvärde** (`bool`): `True` eller `False`. Det är vad en jämförelse som `age >= 18` blir.
- **Villkor:** `if`, `elif` och `else` låter programmet välja väg.
- **Algoritm:** en exakt beskrivning, steg för steg, av hur ett problem löses.
- **Pseudokod och flödesschema:** sätt att planera en algoritm innan du skriver kod. [Mer: Problemlösning](material/problemlosning.md)

#### Uppgifter

##### even

Skriv `lecture1/even/even.py` som läser in ett heltal och skriver ut `even` (jämnt) eller `odd` (udda).

```
Number: 7
odd
```

Tips: `%` ger resten vid division. Vad blir `12 % 2`? Och `7 % 2`? Fundera: är 0 jämnt?

##### largest

Skriv `lecture1/largest/largest.py` som läser in två heltal (ett per rad) och skriver ut det största. Är de lika ska programmet skriva `Equal`.

```
First number: 3
Second number: 8
8
```

Använd `if`, `elif` och `else`. Funktionen `max()` är inte tillåten den här gången!

##### yes_no

Skriv `lecture1/yes_no/yes_no.py` som frågar `Do you like Python?` och svarar:

| Svar | Utskrift |
|---|---|
| `yes` eller `y` | `Great!` |
| `no` eller `n` | `Too bad!` |
| allt annat | `Answer yes or no` |

Stora/små bokstäver och mellanslag runt svaret ska inte spela roll: `YES` och `  yes  ` räknas också som yes.

Tips: `.lower()`, `.strip()` och `or`.

##### grade

Skriv `lecture1/grade/grade.py` som läser in en poäng (0–100) och skriver ut betyget:

| Poäng | 90–100 | 80–89 | 70–79 | 60–69 | 50–59 | 0–49 |
|---|---|---|---|---|---|---|
| **Betyg** | A | B | C | D | E | F |

Under 0 eller över 100: skriv `Invalid score`.

```
Score: 83
B
```

Tänk extra på gränserna: vad ska exakt 50 ge?

---

### Föreläsning 2: Loopar

Mapp: `lecture2/` · 🎬 [Video: Loops](https://cs50.harvard.edu/python/weeks/2/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/2/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 2"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Loop** (iteration): kod som upprepas, med `while` (så länge något är sant) eller `for` (för varje sak i en samling).
- **Lista:** flera värden i ordning, `[1, 2, 3]`. Varje värde har ett **index**, med start på 0.
- **Dictionary:** värden som slås upp med en nyckel, `{"name": "Ada"}`.
- **Debugger:** verktyg som kör koden rad för rad så att du ser vad variablerna innehåller. [Mer: Felsökning](material/felsokning.md)

#### Uppgifter

##### robber

Skriv `lecture2/robber/robber.py` med en **funktion** `robber(text)` som returnerar texten på rövarspråket: varje konsonant dubbleras med ett `o` emellan (`h` → `hoh`). Vokaler (`a e i o u y å ä ö`), mellanslag och andra tecken lämnas som de är. Versaler behålls (`B` → `BoB`).

```python
robber("hello")   # "hohelollolo"
robber("Bo")      # "BoBo"
```

Programmet ska också fråga efter en text, men lägg den delen under `if __name__ == "__main__":` så att testerna kan använda din funktion.

```
Text: hello there
hohelollolo tothoherore
```

Tips: gå igenom texten tecken för tecken med en `for`-loop och bygg upp en ny sträng.

---

### Projekt 1

Gren: `project1` · Med Copilot · [Så gör du](#så-gör-du-ett-projektsteg) · [Om projektet](material/projekt.md)

**Din egen version:** gör en egen version av ett program du själv använder, byggd precis efter din smak. Till exempel ett ritprogram med dina egna penslar, ett schackspel med inbyggd schackträning, eller ett program som förbereder filer för 3D-utskrift. Det får vara mer avancerat än det du lärt dig hittills. Du behöver inte förstå all kod, men du ska kunna förklara programmets flöde och en del av koden noga. [Fler idéer](material/projekt.md#idéer)

Du kan börja från noll, eller **forka ett open source-program**: ta ett befintligt program med en licens som tillåter det, och gör det till ditt eget. Committa originalet först, så syns allt du själv gör. [Förslag på program och så gör du](material/projekt.md#utgå-från-ett-open-source-program)

1. **Önskelista:** skriv i `project/README.md` allt du vill att programmet ska kunna. Dela upp den i **kärnan** (det minsta som går att köra), **måste ha** och **drömmar**.
2. **Bygg kärnan först**, till exempel ett fönster där du kan rita med musen.
3. **En funktion i taget:** det som andra funktioner bygger på först, annars det du vill ha mest. Kör, testa, commit, kryssa av.
4. **Styr AIn:** be den läsa din önskelista, planera innan den skriver kod, och be om små steg. [Så får du bra resultat](material/projekt.md#styr-ain-till-bra-resultat)
5. **Vill du prova något vilt:** gör det i en experimentgren. Blir det bra mergar du in det, annars slänger du grenen. [Så gör du](material/projekt.md#prova-något-vilt-en-experimentgren)

Du redovisar genom att ge en övergripande förklaring av programmets flöde, en ingående förklaring av en utvald del av koden, och dina val. [Så går redovisningen till](material/projekt.md#redovisning)

### Prov

Skriftligt prov på föreläsning 0–2 och begreppen, i en låst miljö. Läraren berättar när. Uppgifterna, begreppen och materialet är bästa förberedelsen.

---

## Del 2: Felhantering och bibliotek

Program som tål felaktig inmatning, och kod som andra har skrivit. Här börjar du också använda Linux.

**Föreläsningar:** [3 Felhantering](#föreläsning-3-felhantering) · [4 Bibliotek](#föreläsning-4-bibliotek)

### Föreläsning 3: Felhantering

Mapp: `lecture3/` · 🎬 [Video: Exceptions](https://cs50.harvard.edu/python/weeks/3/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/3/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 3"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Syntaxfel, exekveringsfel och logiska fel:** programmet går inte att läsa, kraschar medan det körs, eller gör fel sak utan att krascha. [Mer: Felsökning](material/felsokning.md)
- **Undantag** (exception): det Python skapar när något går fel under körningen, t.ex. `ValueError` eller `ZeroDivisionError`.
- **`try`/`except`:** fångar ett undantag så att programmet kan hantera felet i stället för att krascha.
- **Traceback:** felmeddelandet som visar var och varför programmet kraschade. Läs det nerifrån och upp.

#### Uppgifter

##### age

Skriv `lecture3/age/age.py` som frågar efter din ålder och skriver hur gammal du är om 10 år.

```
Age: fifteen
Age: 15
In 10 years you will be 25 years old.
```

Skriver användaren något som inte är ett heltal, eller ett negativt tal, ska programmet fråga igen. Sista raden ska vara exakt `In 10 years you will be <age> years old.`

Tips: `while True`, `try`/`except ValueError` och `break`.

##### divide

Skriv `lecture3/divide/divide.py` som läser in två heltal, en täljare och en nämnare (ett per rad), och skriver ut kvoten med två decimaler.

```
Numerator: 10
Denominator: 3
3.33
```

- Är nämnaren 0: skriv `Cannot divide by zero`.
- Är något av talen inte ett heltal: skriv `That is not an integer`.

Programmet ska inte krascha i något av fallen. Tips: `f"{number:.2f}"` ger två decimaler. Vilka undantag kan uppstå? Prova att framkalla dem först.

---

### Föreläsning 4: Bibliotek

Mapp: `lecture4/` · 🎬 [Video: Libraries](https://cs50.harvard.edu/python/weeks/4/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/4/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 4"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Modul och bibliotek:** kod som någon annan har skrivit och som du hämtar in med `import`. Python har ett stort **standardbibliotek** (`random`, `statistics`, `sys` …).
- **Paket och pip:** fler bibliotek installeras från internet med pip, i terminalen i VS Code: `py -m pip install cowsay`. [Mer: Terminalen och Linux](material/terminal-och-linux.md)
- **Kommandoradsargument:** det som skrivs efter programnamnet, `python greet.py Ada`, och hamnar i listan `sys.argv`.
- **Slumptal:** datorer kan inte slumpa på riktigt. `random` räknar fram tal som *ser* slumpmässiga ut (pseudoslump).
- **API och JSON:** ett sätt för program att hämta data från varandra över internet. [Mer: Webben och API:er](material/webb-och-api.md)

#### Uppgifter

Kör programmen i terminalen (**Terminal → New Terminal**), t.ex. `python greet.py Ada`. Stå i rätt mapp: `cd lecture4/greet`.

##### greet

Skriv `lecture4/greet/greet.py` som hälsar på varje namn som skrivs efter programnamnet, ett per rad.

```
> python greet.py Ada Bo
Hello, Ada!
Hello, Bo!
```

Skrivs inget namn ska programmet avslutas med `sys.exit("Usage: python greet.py NAME ...")`.

##### dice

Skriv `lecture4/dice/dice.py` med en **funktion** `roll(count)` som returnerar en lista med `count` slumpade tärningskast (heltal 1–6). Programmet frågar hur många tärningar, skriver ut kasten och summan.

```
Number of dice: 3
4 1 6
Sum: 11
```

Lägg frågan under `if __name__ == "__main__":` så att testerna kan använda din funktion. Tips: `random.randint`.

##### stats

Skriv `lecture4/stats/stats.py` som läser in tal (ett per rad, decimaltal tillåtna) tills användaren skriver en tom rad. Skriv sedan ut medelvärdet och medianen med två decimaler.

```
Number: 1
Number: 2
Number: 3
Number: 10
Number:
Mean: 4.00
Median: 2.50
```

Använd modulen `statistics`. Vad är skillnaden mellan medel och median? Varför är de så olika här?

---

### Projekt 2

Gren: `project2` · Med Copilot · [Så gör du](#så-gör-du-ett-projektsteg) · [Om projektet](material/projekt.md)

Bygg vidare på ditt projekt, eller börja på ett nytt. **Försök knäcka ditt program:** skriv konstiga saker, tomma svar, bokstäver där det ska vara tal. Lista det som kraschar i `project/README.md` och laga det. Använd ett bibliotek du inte använt förut. Kör projektet i **WSL** med en virtuell miljö.

### Prov

Skriftligt prov på föreläsning 3–4 och begreppen, i en låst miljö. Läraren berättar när. Uppgifterna, begreppen och materialet är bästa förberedelsen.

---

## Del 3: Testning, filer och webbappen

Testa din egen kod och spara data i filer. Projektet blir en webbapp som körs på din egen server.

**Föreläsningar:** [5 Testa din kod](#föreläsning-5-testa-din-kod) · [6 Filer](#föreläsning-6-filer)

### Föreläsning 5: Testa din kod

Mapp: `lecture5/` · 🎬 [Video: Unit Tests](https://cs50.harvard.edu/python/weeks/5/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/5/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 5"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Enhetstest** (unit test): ett litet program som kontrollerar att en funktion ger rätt svar.
- **`assert`:** säger "det här måste vara sant". Är det inte sant misslyckas testet.
- **pytest:** ett verktyg som hittar och kör alla dina tester. Installera med `py -m pip install pytest` i terminalen i VS Code.
- **CI** (continuous integration): testerna körs automatiskt vid varje push. Det är precis vad GitHub Actions gör med dina uppgifter.
- **Klient, server och HTTP:** i projektet blir ditt program en server. [Mer: Webben och API:er](material/webb-och-api.md)

#### Uppgifter

##### vowels

Skriv `lecture5/vowels/vowels.py` med en **funktion** `count_vowels(text)` som returnerar hur många vokaler (`a e i o u y å ä ö`, stora och små) texten har.

```python
count_vowels("Python")   # 2
count_vowels("ÅÄÖ")      # 3
```

Skriv också `lecture5/vowels/test_vowels.py` med **egna tester** för pytest:

```python
from vowels import count_vowels


def test_lowercase():
    assert count_vowels("hello") == 2
```

Kör dina tester i terminalen: `cd lecture5/vowels`, sedan `python -m pytest test_vowels.py`.

GitHub kontrollerar både din funktion **och dina tester**: testerna ska upptäcka felaktiga versioner av funktionen. Fundera på vad som kan gå fel. Stora bokstäver? `å`, `ä` och `ö`? `y`?

---

### Föreläsning 6: Filer

Mapp: `lecture6/` · 🎬 [Video: File I/O](https://cs50.harvard.edu/python/weeks/6/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/6/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 6"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Minne och disk:** variabler finns i minnet (RAM) och försvinner när programmet slutar. Filer sparas på disken och finns kvar. [Mer: Datorn och Python](material/datorn-och-python.md)
- **Sökväg:** var en fil ligger, t.ex. `diary.txt` (i samma mapp) eller `/home/ada/data.csv`.
- **`with open(...)`:** öppnar en fil och stänger den automatiskt. `"r"` läser, `"w"` skriver över, `"a"` lägger till sist.
- **CSV:** en textfil med en tabell, där värdena skiljs åt med komma. Kan öppnas i Excel.
- **Server och process:** i projektet kör du din app på en egen server i WSL. [Mer: Projektet](material/projekt.md#din-server-wsl)

#### Uppgifter

##### diary

Skriv `lecture6/diary/diary.py` som frågar efter dagens anteckning, lägger till den sist i filen `diary.txt` och sedan skriver ut alla anteckningar numrerade.

```
Today's entry: Second day
1. First day
2. Second day
```

Finns inte `diary.txt` ska den skapas. Kör programmet flera gånger. Öppna `diary.txt` och titta.

##### students

Skriv `lecture6/students/students.py` som läser en CSV-fil med kolumnerna `name`, `class` och `score`, och skriver ut eleverna sorterade efter poäng, högst först. Filnamnet ges som kommandoradsargument.

Skapa `lecture6/students/class.csv` att prova med:

```
name,class,score
Bo,TE1B,72
Ada,TE1A,95
Cy,TE1A,88
```

```
> python students.py class.csv
Ada (TE1A): 95
Cy (TE1A): 88
Bo (TE1B): 72
```

- Inget filnamn: `sys.exit("Usage: python students.py FILE")`.
- Filen finns inte: `sys.exit("File not found")`.

Tips: `csv.DictReader`, och `sorted` med `key=` och `reverse=True`.

---

### Projekt 3

Gren: `project3` · Med Copilot · [Så gör du](#så-gör-du-ett-projektsteg) · [Om projektet](material/projekt.md)

Gör projektet till en **webbapp**: ett API med FastAPI, med några tester, och en **webbsida** med Tailwind som använder API:et. Spara data i en fil så att den finns kvar. **Kör appen på din server** i WSL och testa tillgängligheten med Lighthouse.

### Prov

Skriftligt prov på föreläsning 5–6 och begreppen, i en låst miljö. Läraren berättar när. Uppgifterna, begreppen och materialet är bästa förberedelsen.

---

## Överkurs

För dig som vill och hinner, när grunden sitter. Det är meriterande för de högre betygen. Ingår inte i proven.

**Föreläsningar:** [7 Reguljära uttryck](#föreläsning-7-reguljära-uttryck) · [8 Objektorienterad programmering](#föreläsning-8-objektorienterad-programmering) · [9 Mer Python](#föreläsning-9-mer-python)

### Föreläsning 7: Reguljära uttryck

Mapp: `lecture7/` · 🎬 [Video: Regular Expressions](https://cs50.harvard.edu/python/weeks/7/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/7/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 7"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Reguljärt uttryck** (regex): ett mönster som beskriver hur en text ska se ut, t.ex. `\d{3} ?\d{2}` för ett postnummer.
- **Validering:** att kontrollera att indata har rätt form innan programmet använder den.
- **Kontrollsiffra:** en extra siffra, uträknad från de andra, som avslöjar skrivfel.

#### Uppgifter

##### postcode

Skriv `lecture7/postcode/postcode.py` som frågar efter ett postnummer och skriver `Valid` eller `Invalid`.

Ett giltigt postnummer har fem siffror, eventuellt med ett mellanslag efter de tre första (`752 37` eller `75237`). Inget postnummer börjar med 0. Mellanslag runt hela svaret ska inte spela roll.

Tips: `re.fullmatch` och `.strip()`.

##### personal_number

Skriv `lecture7/personal_number/personal_number.py` med en **funktion** `is_valid(number)` som returnerar `True` om `number` är ett giltigt personnummer på formen `YYMMDD-XXXX`, annars `False`. Den som fyllt 100 har `+` i stället för `-`.

Sista siffran är en **kontrollsiffra** enligt Luhn-algoritmen:

1. Ta de tio siffrorna (utan `-`).
2. Multiplicera varannan siffra med 2, med början på den första: 2, 1, 2, 1 …
3. Blir en produkt tvåsiffrig, lägg ihop dess siffror (`14` → `1 + 4 = 5`).
4. Summera allt. Är summan delbar med 10 är numret giltigt.

```python
is_valid("811218-9876")   # True (ett fiktivt nummer)
is_valid("811218-9875")   # False
```

Lägg frågan under `if __name__ == "__main__":`.

---

### Föreläsning 8: Objektorienterad programmering

Mapp: `lecture8/` · 🎬 [Video: Object-Oriented Programming](https://cs50.harvard.edu/python/weeks/8/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/8/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 8"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Klass:** en ritning för en sorts sak, t.ex. `Account`.
- **Objekt:** en sak gjord efter ritningen, t.ex. Adas konto. En klass kan ge många objekt.
- **Attribut:** värden som hör till objektet, t.ex. `balance`.
- **Metod:** en funktion som hör till objektet, t.ex. `withdraw()`.
- **Inkapsling:** objektet vaktar sina egna värden, så att saldot inte kan bli fel av misstag.

#### Uppgifter

##### account

Skriv `lecture8/account/account.py` med en **klass** `Account`:

- `Account("Ada")` skapar ett konto med attributen `owner` (`"Ada"`) och `balance` (`0`).
- `deposit(amount)` ökar saldot.
- `withdraw(amount)` minskar saldot.
- Ett belopp som inte är större än 0, eller ett uttag större än saldot, ska ge `ValueError`. Saldot ska då inte ändras.
- `str(account)` ger t.ex. `Ada: 150 kr`.

```python
account = Account("Ada")
account.deposit(200)
account.withdraw(50)
print(account)          # Ada: 150 kr
account.withdraw(1000)  # ValueError
```

---

### Föreläsning 9: Mer Python

Mapp: `lecture9/` · 🎬 [Video: Et Cetera](https://cs50.harvard.edu/python/weeks/9/) · 📄 [Anteckningar](https://cs50.harvard.edu/python/notes/9/)

> [!IMPORTANT]
> **Koda med!** Skriv *"Föreläsning 9"* i AI-chatten, titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i `scratch.py`, kör den och se att den fungerar. Låt det senaste exemplet ligga kvar, så vet AIn var du är när du skriver *"Fortsätt"*.

#### Begrepp

- **Mängd** (`set`): en samling utan dubbletter.
- **Comprehension:** ett kort sätt att bygga en lista eller dictionary, t.ex. `[x * 2 for x in numbers]`.
- **`lambda`:** en liten namnlös funktion, ofta som `key=` vid sortering.
- **Typannotering:** `def greet(name: str) -> str:` visar vilka typer funktionen tar och ger. Du har redan sett det i FastAPI.

#### Uppgifter

##### word_frequency

Skriv `lecture9/word_frequency/word_frequency.py` med en **funktion** `most_common(text, n)` som returnerar en lista med de `n` vanligaste orden i texten, som tupler `(word, count)`.

- Ord jämförs med små bokstäver: `Hello` och `hello` är samma ord.
- Skiljetecken runt orden ignoreras: `yes,` och `yes!` räknas som `yes`.
- Vid lika antal kommer orden i bokstavsordning.

```python
most_common("Yes, yes! No? yes.", 2)   # [("yes", 3), ("no", 1)]
```

Tips: en dictionary för att räkna, `string.punctuation`, och `sorted` med en `lambda` som sorterar på två saker.

---

### Projekt

Med Copilot · [Så gör du](#så-gör-du-ett-projektsteg) · [Om projektet](material/projekt.md)

Valfritt: validera inmatning med regex, organisera koden i klasser, eller lägg till något eget som du vill lära dig. Fortsätt i grenen för ditt senaste projektsteg, eller gör en ny.

---

[Hjälp och vanliga problem](info/hjalp.md) · [För lärare](info/larare.md) · [Kursplan](info/kursplan.md)

Föreläsningar och Notes: [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/) (Harvard University), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Uppgifterna är egna, utom de som är märkta *Efter CS50P*: de är översatta och bearbetade från kursens problem sets under samma licens.
