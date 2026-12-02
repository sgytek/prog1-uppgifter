# Projektet

[← Startsidan](../README.md)

Efter varje del bygger du vidare på ett **eget projekt**, fritt och med hjälp av en AI-agent. Projektet växer genom kursen: från ett litet terminalprogram till en webbapp som körs på din egen server.

Läs först [Att programmera med en AI-agent](ai-agenter.md). Där står reglerna.

## Var projektet ligger

I mappen `projekt/` i ditt repo `prog1`, bredvid uppgifterna. Arbeta i samma gren som delen (`del1`, `del2` …), så kommer projektet med i din pull request och läraren ser vad du gjort.

```
prog1/
├── hej/
├── summera/
└── projekt/
    ├── README.md      ← vad projektet är, och din reflektion efter varje del
    └── ...
```

Öppna mappen `prog1` i **Antigravity** (**File → Open Folder**). Projektet kommer med till nästa del när din pull request har mergats och du gör nästa gren från `main`.

## Välj ett ämne

Något du tycker är kul eller vet mycket om: din sport, ett spel, musik, mat, ett skolämne, din hobby. Exempel:

- en träningsdagbok
- ett quiz om en film- eller spelserie
- en receptsamling som räknar om portioner
- ett textäventyr
- en budgetkalkylator

## Trappan

Varje steg bygger på förra. Saknar ditt ämne något steg? Prata med läraren.

| Efter | Bygg | Du lär dig också |
|---|---|---|
| **Del 1** | Ett terminalprogram om ditt ämne som frågar något och svarar. Skriv `projekt/README.md`: vad ska projektet bli? | [Datorn och Python](datorn-och-python.md) |
| **Del 2** | Låt programmet göra olika saker beroende på vad användaren svarar. **Rita ett flödesschema** över koden (agenten fick skriva koden, men schemat gör du). | [Problemlösning](problemlosning.md) |
| **Del 3** | Lägg till listor och loopar: flera frågor, poäng, en meny som visas tills man väljer Avsluta. | |
| **Del 4** | **Försök knäcka ditt eget program.** Skriv konstiga saker, tomma svar, bokstäver där det ska vara tal. Lista allt som kraschar i README och laga det. | [Felsökning](felsokning.md) |
| **Del 5** | Använd ett bibliotek: slump, datum eller ett öppet API från nätet. Kör projektet i **WSL** med en virtuell miljö. | [Terminalen och Linux](terminal-och-linux.md) |
| **Del 6** | Gör om programmet till ett **webb-API med FastAPI**, med några tester. Starta det i WSL och prova det på `/docs`. | [Webben och API:er](webb-och-api.md) |
| **Del 7** | Bygg en **webbsida** med Tailwind som använder ditt API. Spara data i en fil så den finns kvar. **Kör det på din server** (nedan). Testa tillgängligheten med Lighthouse. | [Programmering och samhället](samhalle-och-etik.md) |
| **Del 8–10** | Överkurs: validera inmatning med regex, organisera koden i klasser, eller lägg till något eget du vill lära dig. | |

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

Stoppa servern med **Ctrl + C**. Vill du köra en annan gren: `git switch del7` före `git pull`.

**Tänk på:** servern kör koden som finns på GitHub, inte den du har på datorn. Ser du inte din ändring? Har du pushat? Har du kört `git pull`?

## Bedömning

Projekten bedöms tillsammans med uppgifterna och proven. Det läraren tittar efter:

- Kan du **förklara och ändra** koden?
- Har projektet **växt** i varje del, med commits efter hand?
- Är det **anpassat till användaren**: tydliga frågor och felmeddelanden, och tillgängligt?
- Visar din **reflektion** vad du gjorde, vad agenten gjorde och vad du lärde dig?
