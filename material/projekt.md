# Projektet

[← Startsidan](../README.md)

Efter var och en av kursens tre delar arbetar du med ett **eget projekt**, med hjälp av GitHub Copilot. Här får Copilot skriva kod, så du kan bygga mer än du skulle hinna själv.

Det som bedöms är inte hur avancerat programmet är, utan **att du kan läsa och förstå koden och förklara dina val**. Se [Redovisning](#redovisning). Läs också [Att programmera med AI](ai.md).

## Var projektet ligger

I mappen `project/` i ditt repo `prog1`, bredvid uppgifterna. Varje projektsteg görs i en egen gren från `main`: `project1`, `project2` och `project3`. Lämna in steget som en pull request. Steg för steg: [Så gör du ett projektsteg](../README.md#så-gör-du-ett-projektsteg).

```
prog1/
├── lecture0/
├── lecture1/
└── project/
    ├── README.md      ← vad projektet är, dina val och din reflektion
    └── ...
```

Projektet kommer med till nästa steg när din pull request har mergats och du gör nästa gren från `main`.

## Projekt 1: helt fritt

Bygg vad du vill, i Python. Välj något du är nyfiken på. Det får gärna vara mer avancerat än det du har lärt dig hittills, så länge du kan förklara koden. Börja litet och bygg ut.

Några idéer för att visa vad som är möjligt:

**Spel**
- Ett textäventyr där valen leder till olika slut.
- Ett enkelt arkadspel med grafik och tangentbordsstyrning, med biblioteket `pygame`.
- Ett quiz om något du kan mycket om, med poäng och topplista.

**Grafik och konst**
- Generativ konst med `turtle`: mönster, spiraler, fraktaler som ser olika ut varje gång.
- En ritad klocka eller ett solsystem som rör sig.

**Data och diagram**
- Mät något i din vardag, till exempel träning, sömn eller skärmtid, och rita diagram med `matplotlib`.
- Hämta väder från SMHI:s öppna data och visa prognosen.
- Analysera en bok från Project Gutenberg: vanligaste orden, längsta meningen, vem som nämns mest.

**Simulering**
- Kasta tärning en miljon gånger: stämmer sannolikheterna?
- Hur sprids en smitta i en klass? En enkel modell med slump.
- Ett kast med en boll: rita banan med fysikens formler och olika vinklar.

**Verktyg**
- En lösenordsgenerator som också bedömer hur starkt ett lösenord är.
- Glosförhör som frågar om orden du svarat fel på oftare.
- En budget- eller sparkalkylator.
- En chattbot med egna regler som svarar på frågor om något ämne.

Inget av det här passar? Prata med läraren om din egen idé.

## Projekt 2 och 3

Bygg vidare på ditt projekt, eller börja på ett nytt om det passar bättre.

| Efter | Bygg | Läs också |
|---|---|---|
| **Del 2: Felhantering och bibliotek** | **Försök knäcka ditt program.** Skriv konstiga saker, tomma svar, bokstäver där det ska vara tal. Lista allt som kraschar i README och laga det. Använd ett bibliotek du inte använt förut. Kör projektet i **WSL** med en virtuell miljö. | [Felsökning](felsokning.md), [Terminalen och Linux](terminal-och-linux.md) |
| **Del 3: Testning, filer och webbappen** | Gör projektet till en **webbapp**: ett API med FastAPI, med några tester, och en webbsida med Tailwind. Spara data i en fil så att den finns kvar. **Kör appen på din server** (nedan) och testa tillgängligheten med Lighthouse. | [Webben och API:er](webb-och-api.md), [Programmering och samhället](samhalle-och-etik.md) |
| *Överkurs* | Valfritt: validera inmatning med regex, organisera koden i klasser, eller lägg till något eget du vill lära dig. | |

## Bibliotek i projektet

Använder projektet bibliotek som inte följer med Python, till exempel `fastapi`: skriv dem i `project/requirements.txt`, ett per rad. Installera dem på din dator i terminalen i VS Code:

```
py -m pip install -r project/requirements.txt
```

Servern installerar från samma fil (se nedan). Lägger du till ett bibliotek: skriv in det i filen, installera igen, commit och push.

## Din server: WSL

Riktiga webbappar körs på en server, oftast en Linux-dator. Vi låtsas att WSL är den servern. Du utvecklar i Windows, pushar till GitHub, och servern hämtar koden därifrån. Precis så går det till i riktiga företag, fast med en dator i ett datacenter.

```
VS Code (Windows) ── push ──▶ GitHub ── pull ──▶ WSL-servern ──▶ webbläsaren
```

### En gång: förbered servern

Öppna **Ubuntu** (WSL) och kör, ett kommando i taget:

```bash
sudo apt update && sudo apt install -y git gh python3-venv python3-pip
```
```bash
gh auth login
```

Välj **GitHub.com → HTTPS → Login with a web browser** och följ instruktionerna. Därefter:

```bash
gh auth setup-git
```
```bash
gh repo clone prog1 ~/server/prog1
```
```bash
cd ~/server/prog1/project && python3 -m venv .venv
```

### Varje gång: hämta och starta

Pusha först från GitHub Desktop. Sedan i WSL:

```bash
cd ~/server/prog1 && git pull
```
```bash
cd project && source .venv/bin/activate && pip install -r requirements.txt
```
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Öppna http://localhost:8000 i webbläsaren i Windows. Din app körs nu på din server.

Stoppa servern med **Ctrl + C**. Vill du köra en annan gren: `git switch project3` före `git pull`.

**Tänk på:** servern kör koden som finns på GitHub, inte den du har på datorn. Ser du inte din ändring? Har du pushat? Har du kört `git pull`?

## Redovisning

Varje projektsteg redovisas i ett kort samtal med läraren, vid datorn. Du behöver inte ha byggt något stort. Du ska visa att du **kan läsa kod, förstå den och göra medvetna val**. Det är just det programmerare gör mest när AI skriver mycket av koden.

### Förbered

Skriv under rubriken **Mina val** i `project/README.md`:

- **Vad programmet gör**, i några meningar.
- **En del av koden du kan förklara noga**, till exempel en funktion eller en loop. Rita gärna ett [flödesschema](problemlosning.md) över den.
- **Minst två val du gjorde.** Vad bad du Copilot om? Vilka förslag tog du, ändrade eller sa nej till, och varför?
- **Vad som var svårt**, och vad du lärde dig.

### Under redovisningen

1. **Visa programmet** när det körs.
2. **Förklara den del du har valt**, rad för rad, med egna ord.
3. **Läraren pekar på en annan del:** vad gör den? Vad händer om användaren skriver till exempel 0, ingenting eller en bokstav? Följ koden steg för steg.
4. **Dina val:** varför löste du det så? Fanns det något annat sätt?
5. **Ändra något på plats**, till exempel en text, en regel eller en gräns, och kör igen.

### Vad läraren tittar efter

| | Läsa och förstå koden | Val |
|---|---|---|
| **E** | Förklarar med egna ord vad en enklare del gör, och kan följa koden för ett givet exempel. | Kan berätta vad du bad om och vad du valde. |
| **C** | Förklarar hur delarna hänger ihop, och vad som händer i olika fall, även när något går fel. Gör en ändring på plats. | Motiverar dina val och vad du ändrade i Copilots förslag. |
| **A** | Förklarar även svårare delar och ser brister i koden, till exempel fall som inte hanteras, otydliga namn eller problem för användaren. Gör ändringar självständigt. | Jämför olika lösningar och förklarar varför du valde som du gjorde. |

Läraren tittar också på att projektet har **vuxit med commits efter hand**, och att det är **anpassat till användaren**: tydliga frågor och felmeddelanden, och tillgängligt.
