# Projektet

[← Startsidan](../README.md)

Efter var och en av kursens tre delar bygger du vidare på ett **eget projekt**, fritt och med hjälp av en AI-agent. Projektet växer genom kursen: från ett litet terminalprogram till en webbapp som körs på din egen server.

Läs först [Att programmera med en AI-agent](ai-agenter.md). Där står reglerna.

## Var projektet ligger

I mappen `projekt/` i ditt repo `prog1`, bredvid uppgifterna. Varje projektsteg görs i en egen gren från `main`: `projekt1`, `projekt2` och `projekt3`. Lämna in steget som en pull request med titeln `Projekt N`, precis som en föreläsning.

```
prog1/
├── hej/
├── summera/
└── projekt/
    ├── README.md      ← vad projektet är, och din reflektion efter varje projektsteg
    └── ...
```

Öppna mappen `prog1` i **Antigravity** (**File → Open Folder**). Projektet kommer med till nästa steg när din pull request har mergats och du gör nästa gren från `main`.

## Välj ett ämne

Något du tycker är kul eller vet mycket om: din sport, ett spel, musik, mat, ett skolämne, din hobby. Exempel:

- en träningsdagbok
- ett quiz om en film- eller spelserie
- en receptsamling som räknar om portioner
- ett textäventyr
- en budgetkalkylator

## Trappan

Ett steg efter varje del. Varje steg bygger på förra. Saknar ditt ämne något steg? Prata med läraren.

| Efter | Bygg | Läs också |
|---|---|---|
| **Del 1: Grunderna** | Ett terminalprogram om ditt ämne. Det ska fråga användaren saker, göra olika saker beroende på svaren och upprepa något, till exempel en meny som visas tills man väljer Avsluta eller ett quiz med poäng. Skriv `projekt/README.md`: vad ska projektet bli? **Rita ett flödesschema** över en del av koden. Agenten får skriva koden, men schemat gör du. | [Datorn och Python](datorn-och-python.md), [Problemlösning](problemlosning.md) |
| **Del 2: Felhantering och bibliotek** | **Försök knäcka ditt eget program.** Skriv konstiga saker, tomma svar, bokstäver där det ska vara tal. Lista allt som kraschar i README och laga det. Använd sedan ett bibliotek: slump, datum eller ett öppet API från nätet. Kör projektet i **WSL** med en virtuell miljö. | [Felsökning](felsokning.md), [Terminalen och Linux](terminal-och-linux.md) |
| **Del 3: Testning, filer och webbappen** | Gör om programmet till ett **webb-API med FastAPI**, med några tester. Bygg en **webbsida** med Tailwind som använder API:et. Spara data i en fil så att den finns kvar. **Kör appen på din server** (nedan) och testa tillgängligheten med Lighthouse. | [Webben och API:er](webb-och-api.md), [Programmering och samhället](samhalle-och-etik.md) |
| *Överkurs* | Valfritt: validera inmatning med regex, organisera koden i klasser, eller lägg till något eget du vill lära dig. | |

## Din server: WSL

Riktiga webbappar körs på en server, oftast en Linux-dator. Vi låtsas att WSL är den servern. Du utvecklar i Windows, pushar till GitHub, och servern hämtar koden därifrån. Precis så går det till i riktiga företag, fast med en dator i ett datacenter.

```
Antigravity (Windows) ── push ──▶ GitHub ── pull ──▶ WSL-servern ──▶ webbläsaren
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
cd ~/server/prog1/projekt && python3 -m venv .venv
```

### Varje gång: hämta och starta

Pusha först från Antigravity eller GitHub Desktop. Sedan i WSL:

```bash
cd ~/server/prog1 && git pull
```
```bash
cd projekt && source .venv/bin/activate && pip install -r requirements.txt
```
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

Öppna http://localhost:8000 i webbläsaren i Windows. Din app körs nu på din server.

Stoppa servern med **Ctrl + C**. Vill du köra en annan gren: `git switch projekt3` före `git pull`.

**Tänk på:** servern kör koden som finns på GitHub, inte den du har på datorn. Ser du inte din ändring? Har du pushat? Har du kört `git pull`?

## Bedömning

Projekten bedöms tillsammans med uppgifterna och proven. Det läraren tittar efter:

- Kan du **förklara och ändra** koden?
- Har projektet **växt** i varje steg, med commits efter hand?
- Är det **anpassat till användaren**: tydliga frågor och felmeddelanden, och tillgängligt?
- Visar din **reflektion** vad du gjorde, vad agenten gjorde och vad du lärde dig?
