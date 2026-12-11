# Kursplan och vidareutveckling

[← Lärarinstruktioner](larare.md)

Anteckningar om kursens upplägg och vad som återstår att bygga. Kursen följer ämnesplanen för Programmering nivå 1 ([SKOLFS 2024:100](https://syllabuswebb.skolverket.se/subject/PROG/1/pdf), nivåkod PROG1000X). Den lägger mer vikt vid professionella verktyg, devops och AI-stödd utveckling än ämnesplanen uttryckligen kräver.

## Profil

- **Professionellt arbetssätt från dag ett.** Git, grenar, pull requests, kodgranskning och automatiska tester (CI) i GitHub Actions.
- **Linux som server.** Eleverna kör sina projekt i WSL, som en simulerad server. Det är krångligt att hyra en VPS per elev. Nivån är medvetet enkel: pusha till GitHub, `git pull` i WSL och starta med `uvicorn`, så att appen nås i webbläsaren. Det räcker för att diskutera exekveringsmiljö, processer, portar och paket.
- **AI-stödd utveckling med GitHub Copilot** (Copilot Student, gratis via GitHub Education). Till föreläsningar och uppgifter får eleverna fråga Copilot, men skriver all kod själva. I projekten får Copilot skriva kod, och redovisningen bygger på att eleven förklarar koden och sina val. Att läsa och förstå kod och göra medvetna val väger tyngre än hur avancerat programmet är.
- **Egen takt, förståelse före tempo.** Kursen har tre delar (Del 1–3) med två eller tre CS50P-föreläsningar var. Föreläsning 7–9 är överkurs och meriterande för höga betyg. Eleverna väljer själva video eller anteckningar, bara de kodar med aktivt.
- **Eget material.** CS50P är grunden, men kursen har eget material i [`material/`](../material/) med begrepp och kodexempel. Där täcks det CS50P saknar.
- **Grunden prövas individuellt.** Efter varje del skrivs ett skriftligt prov i låst miljö (Trelson). Där syns vad eleven själv kan, så AI-stödet i projekten undergräver inte bedömningen.

## Upplägg

**Varje föreläsning:**

1. **Föreläsning med kod-längs**, från CS50P. Video eller anteckningar, eleven väljer.
2. **Uppgifter** som eleven skriver själv, i mappen `lectureN/` direkt i `main`. Copilot Chat får användas för frågor, kodförslagen ska vara avstängda. De testas automatiskt med check50 vid push.
3. **Inlämning** av länken till mappen `lectureN/` i Classroom, med feedback där. Inga grenar för uppgifterna: det håller det enkelt, och grenar och pull requests övas i projekten.

**Efter varje del:**

1. **Projektsteg** med Copilot, scope enligt projekttrappan nedan. Mappen `project/` i elevens repo, gren `projectN` och en egen pull request.
2. **Skriftligt prov** i låst miljö (Trelson) på delens föreläsningar och begrepp.

**Redovisning av projektet:** ett kort samtal vid datorn. Eleven behöver inte förstå all kod. Eleven visar programmet, förklarar programmets flöde i stora drag, förklarar en förberedd del ingående rad för rad och följer den med givna indata, placerar en del läraren pekar ut i flödet, motiverar sina val och gör en ändring på plats. Underlaget och bedömningen per betygsnivå står i [material/projekt.md](../material/projekt.md#redovisning).

## Delar

| Del | CS50P | Föreläsning och uppgifter | Status |
|---|---|---|---|
| **1: Grunderna** | 0 | Variabler och funktioner: `hello`, `addition`, `einstein`, `faces` (de två sista efter CS50P) | Klar |
| | 1 | Villkor: `even`, `largest`, `yes_no`, `grade` | Klar |
| | 2 | Loopar: `robber` | Klar, men bara en uppgift |
| **2: Felhantering och bibliotek** | 3 | Felhantering: `age`, `divide` | Klar |
| | 4 | Bibliotek: `greet`, `dice`, `stats` | Klar |
| **3: Testning, filer och webbappen** | 5 | Testa din kod: `vowels` (eleven skriver egna pytest-tester, som kontrolleras mot buggiga versioner) | Klar |
| | 6 | Filer: `diary`, `students` | Klar |
| **Överkurs** | 7 | Reguljära uttryck: `postcode`, `personal_number` | Klar |
| | 8 | Objektorienterad programmering: `account` | Klar |
| | 9 | Mer Python: `word_frequency` | Klar |

Alla uppgifter har tester som är provkörda mot egna lösningar och mot felaktiga lösningar. Testning och filer (föreläsning 5 och 6) ligger formellt på nivå 2, liksom OOP, men behövs för de professionella verktygen och projekten. Är tiden knapp är de först att krympa.

`vowels` behöver pytest. Den listas under `dependencies` i `tester/vowels/.cs50.yml`, och `ci/kor_tester.py` installerar den innan testerna körs (check50 `--dev` hoppar annars över det).

**Tid:** 100 poäng är ungefär 60–70 effektiva timmar. Räkna med 6–10 timmar per föreläsning inklusive uppgifter, 4–6 timmar per projektsteg och tid för proven. Del 1 får gärna ta mest tid.

## Projekttrappan

Ett projekt som växer genom kursen, ett steg efter varje del. Elevtexten finns i [material/projekt.md](../material/projekt.md).

| Efter | Scope | Det eleven tränar och diskuterar |
|---|---|---|
| Del 1 | **Helt fritt**, med idélista i elevmaterialet (spel, generativ konst, data och diagram, simuleringar, verktyg). Får vara mer avancerat än eleven kan skriva själv. | Läsa och förklara kod, flödesschema, att välja |
| Del 2 | **Försök knäcka programmet** och laga det. Använd ett bibliotek eller öppet API. Virtuell miljö och `pip` i WSL. | Feltyper, att förebygga fel, paket, beroenden, Linux |
| Del 3 | **FastAPI-backend** med tester, **Tailwind-frontend**, lagring i fil, körs på WSL-servern. Gärna i par via pull requests. | HTTP, klient och server, portar, processer, gränssnitt, tillgänglighet |

**Tekniska val:**
- **Tailwind via CDN** (`<script>`-tagg i en HTML-fil som FastAPI serverar). Då slipper eleverna Node och byggsteg.
- **Tillgänglighet:** kör Lighthouse i Chrome (Accessibility) på frontenden och åtgärda det som hittas.
- **Deployment i WSL:** push till GitHub, `git pull` i WSL och `uvicorn main:app --host 0.0.0.0`. Appen nås på `localhost:8000` i Windows. Stegen står i [material/projekt.md](../material/projekt.md#din-server-wsl). Möjliga fördjupningar senare: systemd-tjänst, nginx, self-hosted runner för automatisk deployment.

## Ämnesplanen och var den täcks

| Ämnesplanen (nivå 1) | Täcks genom |
|---|---|
| Programmeringens möjligheter och begränsningar utifrån datorns funktionssätt | [Datorn och Python](../material/datorn-och-python.md), [Datatyper](../material/datatyper.md) (flyttal). Prov. |
| Samspelet mellan program, exekveringsmiljö, OS och hårdvara | WSL som server, Actions-körningen som en annan maskin ("fungerar hos mig men inte där"), projekt Del 2–3 |
| Datavetenskapliga begrepp och principer | Avsnittet Begrepp under varje del i README, materialsidorna och CS50P:s Notes. Prov. |
| Strukturerad problemlösning | Uppgifterna, projekten |
| Pseudokod och diagramteknik | [Problemlösning](../material/problemlosning.md), projekt Del 1 (flödesschema) |
| Programmering i textbaserat språk | Python |
| Verktyg: IDE och versionshantering | VS Code, GitHub Copilot, git, GitHub Desktop, pull requests |
| Grundläggande kontrollstrukturer | Föreläsning 0–2 |
| Skapa enkla program som löser en uppgift | Uppgifterna |
| Sociala aspekter av programmering | [Programmering och samhället](../material/samhalle-och-etik.md). Diskussion behövs i undervisningen. |
| Hitta, åtgärda och förebygga fel | [Felsökning](../material/felsokning.md) (traceback, debuggern), röda tester i CI, föreläsning 3 och 5, projekt Del 2 |
| Enklare undantagshantering | Föreläsning 3 |
| Namngivning, kommentarer, strukturerad kod | Kodgranskning i pull requests. Gör det till uttryckliga kriterier i feedbacken. |
| Gränssnitt mellan program och användare | Terminalprogram, FastAPI och frontend i projektet |
| Syftet: programspråk, traditioner och nya trender | AI-stödd utveckling, språkjämförelse i [Programmering och samhället](../material/samhalle-och-etik.md) |
| Syftet: etik | [Programmering och samhället](../material/samhalle-och-etik.md), [Att programmera med AI](../material/ai.md) |
| Syftet: projekt, enskilt eller i grupp | Projekttrappan, slutprojekt i par |
| Betygskriterierna: anpassning till syfte, användare och tillgänglighet | Projekten, Lighthouse i projekt Del 3 |

## Att göra

- [ ] **Prov:** frågebank för Del 1, 2 och 3 i Trelson.
- [ ] **Sociala aspekter och etik:** planera ett par diskussionstillfällen utifrån materialsidan.
- [ ] **Fler uppgifter i föreläsning 2** (har bara `robber`), t.ex. en uppgift med lista och en med dictionary.
- [ ] **Testa innan start:**
  - Copilot Student för eleverna: verifiering via GitHub Education, ålderskrav, GDPR och skolans avtal. Kolla med IT.
  - Copilot som handledare: `mall/.github/instructions/uppgifter.instructions.md` gäller bara föreläsningsmapparna `lecture*/` och `scratch.py` (via `applyTo`), så nya uppgifter täcks utan att mallen ändras. Prova i VS Code att Copilot ger ledtrådar i en uppgiftsmapp och skriver kod fritt i `project/`. Kontrollera under **Chat: Open Customizations** att filen hittas. Instruktionen gäller bara när filer i mapparna är med i frågan, inte när eleven frågar utan öppen fil. Den gäller inte heller i Copilot Chat på github.com.
  - WSL på elevdatorerna: `apt install gh`, `gh auth login` och `gh repo clone prog1` enligt [projekt.md](../material/projekt.md#din-server-wsl), och att `localhost:8000` nås från Windows.
  - `vowels` i GitHub Actions: pytest installeras och testerna går igenom. Provkört lokalt, inte i Actions.
