# Kursplan och vidareutveckling

[← Lärarinstruktioner](larare.md)

Anteckningar om kursens upplägg och vad som återstår att bygga. Kursen följer ämnesplanen för Programmering nivå 1 ([SKOLFS 2024:100](https://syllabuswebb.skolverket.se/subject/PROG/1/pdf), nivåkod PROG1000X). Den lägger mer vikt vid professionella verktyg, devops och AI-stödd utveckling än ämnesplanen uttryckligen kräver.

## Profil

- **Professionellt arbetssätt från dag ett.** Git, grenar, pull requests, kodgranskning och automatiska tester (CI) i GitHub Actions.
- **Linux som server.** Eleverna kör sina projekt i WSL, som en simulerad server. Det är krångligt att hyra en VPS per elev. Nivån är medvetet enkel: pusha till GitHub, `git pull` i WSL och starta med `uvicorn`, så att appen nås i webbläsaren. Det räcker för att diskutera exekveringsmiljö, processer, portar och paket.
- **AI-stödd utveckling.** Efter varje del finns ett projektmoment där eleverna bygger fritt med en AI-agent (Antigravity, gratis för elever).
- **Egen takt, förståelse före tempo.** Del 1–7 är kursen. Del 8–10 är överkurs och meriterande för höga betyg. Eleverna väljer själva video eller anteckningar, bara de kodar med aktivt.
- **Eget material.** CS50P är grunden, men kursen har eget material i [`material/`](../material/) med begrepp och kodexempel. Där täcks det CS50P saknar.
- **Grunden prövas individuellt.** Efter varje del skrivs ett skriftligt prov i låst miljö (Trelson). Där syns vad eleven själv kan, så AI-stödet i projekten undergräver inte bedömningen.

## Varje del

1. **Föreläsning med kod-längs**, från CS50P.
2. **Uppgifter**, utan AI-agent (CS50 Duck är tillåten). De testas automatiskt med check50 vid push och lämnas in som pull request.
3. **Projektmoment** med AI-agent. Scope enligt projekttrappan nedan. Ligger i mappen `projekt/` i elevens repo, i delens gren, så det ingår i pull requesten.
4. **Skriftligt prov** i låst miljö.

**Regel för projektmomentet:** eleven ska kunna förklara och ändra all kod i projektet. Kontrollera det med muntliga frågor vid granskning, till exempel "förklara den här funktionen" eller "ändra X nu".

## Delar

| Del | CS50P | Innehåll | Status |
|---|---|---|---|
| 1 | 0 | Variabler och funktioner | Klar |
| 2 | 1 | Villkor | Klar |
| 3 | 2 | Loopar och listor | Klar |
| 4 | 3 | Felhantering: `alder`, `dela` | Klar |
| 5 | 4 | Bibliotek: `halsa`, `tarning`, `statistik` | Klar |
| 6 | 5 | Testa din kod: `vokaler` (eleven skriver egna pytest-tester, som kontrolleras mot buggiga versioner) | Klar |
| 7 | 6 | Filer: `dagbok`, `elever` | Klar |
| 8 | 7 | Överkurs. Reguljära uttryck: `postnummer`, `personnummer` | Klar |
| 9 | 8 | Överkurs. Objektorienterad programmering: `konto` | Klar |
| 10 | 9 | Överkurs. Mer Python: `ordfrekvens` | Klar |

Alla uppgifter har tester som är provkörda mot egna lösningar och mot felaktiga lösningar. Testning och filer (Del 6 och 7) ligger formellt på nivå 2, liksom OOP, men behövs för de professionella verktygen och projekten. Är tiden knapp är de först att krympa.

`vokaler` behöver pytest. Den listas under `dependencies` i `tester/vokaler/.cs50.yml`, och `ci/kor_tester.py` installerar den innan testerna körs (check50 `--dev` hoppar annars över det).

**Tid:** 100 poäng är ungefär 60–70 effektiva timmar. Räkna med 8–12 timmar per del inklusive uppgifter, plus 2–3 timmar per projektmoment och tid för prov. Håll två till fyra uppgifter per del.

## Projekttrappan

Ett projekt som växer genom kursen. Varje steg bygger vidare på förra, så att FastAPI-steget får egen logik att lägga bakom API:et.

| Efter | Scope | Det eleven tränar och diskuterar |
|---|---|---|
| Del 1 | Ett litet terminalprogram om ett eget intresse | Tolk, terminal, vad som händer när man kör ett program |
| Del 2 | Ge programmet valmöjligheter. **Rita ett flödesschema av koden agenten skrev.** | Pseudokod och diagramteknik, att läsa andras kod |
| Del 3 | Ett spel eller quiz med listor och loopar | Algoritm, datastrukturer |
| Del 4 | **Försök knäcka ditt eget program** och låt agenten laga det | Syntaxfel, logiska fel och exekveringsfel, att förebygga fel |
| Del 5 | Använd ett bibliotek eller öppet API. Virtuell miljö och `pip` i WSL. | Paket, beroenden, Linux, operativsystem |
| Del 6 | Gör om logiken till ett **FastAPI-backend**, med tester | HTTP, klient och server, portar, `localhost`, processer, tester i CI |
| Del 7 | **Tailwind-frontend** och **deployment till WSL-servern**. Slutprojekt, gärna i par via pull requests. | Gränssnitt, tillgänglighet, CI/CD, drift |

**Tekniska val:**
- **Tailwind via CDN** (`<script>`-tagg i en HTML-fil som FastAPI serverar). Då slipper eleverna Node och byggsteg.
- **Tillgänglighet:** kör Lighthouse i Chrome (Accessibility) på frontenden och åtgärda det som hittas.
- **Deployment i WSL:** push till GitHub, `git pull` i WSL och `uvicorn main:app --host 0.0.0.0`. Appen nås på `localhost:8000` i Windows. Stegen står i [material/projekt.md](../material/projekt.md#din-server-wsl). Möjliga fördjupningar senare: systemd-tjänst, nginx, self-hosted runner för automatisk deployment.

## Ämnesplanen och var den täcks

| Ämnesplanen (nivå 1) | Täcks genom |
|---|---|
| Programmeringens möjligheter och begränsningar utifrån datorns funktionssätt | [Datorn och Python](../material/datorn-och-python.md), [Datatyper](../material/datatyper.md) (flyttal). Prov. |
| Samspelet mellan program, exekveringsmiljö, OS och hårdvara | WSL som server, Actions-körningen som en annan maskin ("fungerar hos mig men inte där"), projekt Del 5–7 |
| Datavetenskapliga begrepp och principer | Avsnittet Begrepp under varje del i README, materialsidorna och CS50P:s Notes. Prov. |
| Strukturerad problemlösning | Uppgifterna, projekten |
| Pseudokod och diagramteknik | [Problemlösning](../material/problemlosning.md), projekt Del 2 (flödesschema) |
| Programmering i textbaserat språk | Python |
| Verktyg: IDE och versionshantering | VS Code, Antigravity, git, GitHub Desktop, pull requests |
| Grundläggande kontrollstrukturer | Del 1–3 |
| Skapa enkla program som löser en uppgift | Uppgifterna |
| Sociala aspekter av programmering | [Programmering och samhället](../material/samhalle-och-etik.md). Diskussion behövs i undervisningen. |
| Hitta, åtgärda och förebygga fel | [Felsökning](../material/felsokning.md) (traceback, debuggern), röda tester i CI, Del 4, Del 6, projekt Del 4 |
| Enklare undantagshantering | Del 4 |
| Namngivning, kommentarer, strukturerad kod | Kodgranskning i pull requests. Gör det till uttryckliga kriterier i feedbacken. |
| Gränssnitt mellan program och användare | Terminalprogram, FastAPI och frontend i projektet |
| Syftet: programspråk, traditioner och nya trender | AI-stödd utveckling, språkjämförelse i [Programmering och samhället](../material/samhalle-och-etik.md) |
| Syftet: etik | [Programmering och samhället](../material/samhalle-och-etik.md), [AI-agenter](../material/ai-agenter.md) |
| Syftet: projekt, enskilt eller i grupp | Projekttrappan, slutprojekt i par |
| Betygskriterierna: anpassning till syfte, användare och tillgänglighet | Projekten, Lighthouse i Del 7 |

## Att göra

- [ ] **Prov:** frågebank per del i Trelson.
- [ ] **Sociala aspekter och etik:** planera ett par diskussionstillfällen utifrån materialsidan.
- [ ] **Fler uppgifter i Del 3** (har bara `rovarsprak`), t.ex. en uppgift med lista och en med dictionary.
- [ ] **Testa innan start:**
  - Fungerar Antigravity för eleverna? Konton, ålderskrav, GDPR och skolans avtal. Kolla med IT.
  - WSL på elevdatorerna: `apt install gh`, `gh auth login` och `gh repo clone prog1` enligt [projekt.md](../material/projekt.md#din-server-wsl), och att `localhost:8000` nås från Windows.
  - `vokaler` i GitHub Actions: pytest installeras och testerna går igenom. Provkört lokalt, inte i Actions.
