# Programmering 1: Python

**[Så jobbar du](#så-jobbar-du-i-kursen)** · **[Kom igång](#kom-igång)** · **[Så gör du en del](#så-gör-du-en-del)** · **[Delarna](#delarna)** · **[Material](#material)** · **[Hjälp](info/hjalp.md)**

Spara den här sidan som bokmärke. Här finns allt du behöver i kursen.

---

## Så jobbar du i kursen

- **Jobba i din egen takt.** Att verkligen förstå är viktigare än att hinna långt. Det du förstår i Del 1 bygger du på resten av kursen. Kör du fast: fråga hellre än att hoppa över.
- **Välj hur du lär dig bäst.** Varje del har en föreläsning som video och som text (anteckningarna). Gillar du att läsa går anteckningarna ofta snabbare. Lär du dig bäst av att se och höra, ta videon. Det viktiga är att du **följer med aktivt**: skriv koden själv, kör den och ändra i den.
- **Del 1–7 är kursen.** Sikta på att hinna dem i lugn och jämn takt.
- **Del 8–10 är överkurs.** För dig som vill och hinner. Det är meriterande för de högre betygen, men först när grunden sitter.
- **Varje del avslutas med ett skriftligt prov** i en låst miljö. Läraren berättar när.
- **AI:** till uppgifterna använder du ingen AI-agent, men gärna [CS50 Duck](https://cs50.ai) som handledare. I [projektet](material/projekt.md) får du bygga fritt med en AI-agent.

### Delarna

| Del | Innehåll | |
|---|---|---|
| [1](#del-1-variabler-och-funktioner) | Variabler och funktioner | Kurs |
| [2](#del-2-villkor) | Villkor | Kurs |
| [3](#del-3-loopar) | Loopar | Kurs |
| [4](#del-4-felhantering) | Felhantering | Kurs |
| [5](#del-5-bibliotek) | Bibliotek | Kurs |
| [6](#del-6-testa-din-kod) | Testa din kod | Kurs |
| [7](#del-7-filer) | Filer | Kurs |
| [8](#del-8-reguljära-uttryck) | Reguljära uttryck | Överkurs |
| [9](#del-9-objektorienterad-programmering) | Objektorienterad programmering | Överkurs |
| [10](#del-10-mer-python) | Mer Python | Överkurs |

### Material

Förklaringar med kodexempel, utöver föreläsningarna. Länkarna finns också under varje del där de passar.

- [Datorn och Python](material/datorn-och-python.md): tolk, exekveringsmiljö, operativsystem, minne, ettor och nollor
- [Datatyper](material/datatyper.md): sträng, heltal, flyttal och varför `0.1 + 0.2` inte blir `0.3`
- [Problemlösning](material/problemlosning.md): algoritmer, pseudokod och flödesscheman
- [Felsökning](material/felsokning.md): tre sorters fel, läsa en traceback, debuggern
- [Terminalen och Linux](material/terminal-och-linux.md): kommandon, WSL, paket, virtuell miljö, processer
- [Webben och API:er](material/webb-och-api.md): klient och server, HTTP, portar, JSON, FastAPI, Tailwind, tillgänglighet
- [Att programmera med en AI-agent](material/ai-agenter.md)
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

---

## Så gör du en del

Alla delar görs på samma sätt. Byt `N` mot delens nummer.

**1. Skapa en gren** i GitHub Desktop
- **Current branch** → `main` → **Fetch origin** (och **Pull origin** om den visas).
- **Current branch → New branch** → `delN` → **Create branch** → **Publish branch**.
- En *gren* (branch) är en egen version av koden. Där kan du arbeta utan att ändra i `main`, huvudgrenen. *Fetch* och *Pull* hämtar det senaste från GitHub. *Publish* lägger upp den nya grenen där.

**2. Gå igenom föreläsningen och koda med.** Video eller anteckningar, välj det som fungerar bäst för dig. Länkarna finns under varje del nedan.
- **Pausa** varje gång det kommer kod.
- **Skriv samma kod själv** i VS Code, i en mapp för föreläsningen (namnet står under varje del, t.ex. `forelasning0`). Skriv koden, kopiera den inte.
- **Kör koden** och se att den fungerar. Gör den inte det? Leta efter skillnaden.
- **Ändra något** och kör igen. Vad händer?

Du lär dig programmera med händerna, inte genom att titta på någon annan. Läs också **Begrepp** under delen.

**3. Gör uppgifterna.** Varje uppgift är en **mapp** med en **Python-fil** i. `hej/hej.py` betyder: mappen `hej`, och i den filen `hej.py`.
- **I VS Code:** högerklicka i fillistan till vänster → **New Folder…** → `hej`. Högerklicka sedan på mappen `hej` → **New File…** → `hej.py`.
- **Eller i terminalen** (**Terminal → New Terminal**): `mkdir hej`, sedan `code hej/hej.py`.

Namnen måste stämma exakt, med små bokstäver, annars hittar testerna inte din kod. Kör programmet med ▶ uppe till höger i VS Code.

`<namn>` i en uppgift betyder: här ska det stå något som ändras, till exempel det användaren skrev in. Skriv inte ut `<` och `>`.

**4. Spara och testa**, varje gång något fungerar
- GitHub Desktop: skriv vad du gjort i **Summary** → **Commit to delN** → **Push origin**.
  - En *commit* sparar en ögonblicksbild av koden med en kort beskrivning. Du kan alltid gå tillbaka till den. *Push* skickar dina commits till GitHub.
- **Repository → View on GitHub** → fliken **Actions**. Efter ungefär en minut: ✅ eller ❌.
  - *GitHub Actions* låter GitHub köra program åt dig när något händer i repot. Här kör det testerna varje gång du pushar. Programmerare använder samma teknik för att testa all ny kod automatiskt (*continuous integration*, CI). Tekniken används också för att lägga ut ny kod på en server eller webbplats så fort den är klar (*continuous deployment*, CD).
- ❌? Klicka på körningen och läs vad som är fel. Rätta och gör om.

**5. Bygg vidare på ditt projekt** med en AI-agent, enligt **Projekt** under delen. Se [Projektet](material/projekt.md).

**6. Lämna in** när allt är ✅ (eller när du har kört fast)
- GitHub Desktop: **Create Pull Request**. Titel: `Del N` → **Create pull request**.
  - En *pull request* är en begäran om att föra in din grens ändringar i `main`. Där kan läraren läsa koden, kommentera enskilda rader och godkänna. Programmerare granskar varandras kod på samma sätt i arbetslivet.
- **Reviewers** → `mg-edu`.
- Lämna in länken till din pull request i Classroom.

**7. Feedback.** Du får ett mejl när läraren har svarat.
- **Changes requested:** rätta i samma gren, commit och push igen.
- **Approved:** **Merge pull request → Confirm merge**. Klart! *Merge* för in grenens ändringar i `main`.

**8. Prov** på delen, när läraren säger till.

---

## Del 1: Variabler och funktioner

Gren: `del1`

### 🎬 [Föreläsning 0: Functions, Variables](https://cs50.harvard.edu/python/weeks/0/)

### 📄 [Anteckningar till föreläsning 0](https://cs50.harvard.edu/python/notes/0/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning0`, kör den och se att den fungerar.

### Begrepp

- **Källkod:** programmet som text, det du skriver i `.py`-filen.
- **Tolk:** programmet `python`, som läser din kod och kör den rad för rad. [Mer: Datorn och Python](material/datorn-och-python.md)
- **Variabel:** ett namn på ett värde i datorns minne, t.ex. `namn = "Ada"`.
- **Datatyp:** vilken sorts värde det är: text (`str`), heltal (`int`), decimaltal (`float`). [Mer: Datatyper](material/datatyper.md)
- **Funktion:** en namngiven bit kod som gör något, t.ex. `print()`. Det du skickar in kallas **argument**, det som kommer tillbaka **returvärde**.

### Uppgifter

#### hej

Skriv `hej/hej.py` som frågar efter ett namn och hälsar.

```
Vad heter du? Ada
Hej, Ada!
```

Programmet ska skriva ut exakt `Hej, <namn>!`, med mellanslag efter kommatecknet och utropstecken sist. Frågan får se ut hur du vill.

#### summera

Skriv `summera/summera.py` som läser in två heltal (ett per rad) och skriver ut summan.

```
Första talet: 2
Andra talet: 3
5
```

Fundera: vad händer om du glömmer `int()`? Prova!

### Projekt

Välj ett ämne du tycker om och bygg ett litet terminalprogram om det, med en AI-agent. Skriv i `projekt/README.md` vad projektet ska bli. [Så gör du](material/projekt.md)

---

## Del 2: Villkor

Gren: `del2`

### 🎬 [Föreläsning 1: Conditionals](https://cs50.harvard.edu/python/weeks/1/)

### 📄 [Anteckningar till föreläsning 1](https://cs50.harvard.edu/python/notes/1/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning1`, kör den och se att den fungerar.

### Begrepp

- **Sanningsvärde** (`bool`): `True` eller `False`. Det är vad en jämförelse som `alder >= 18` blir.
- **Villkor:** `if`, `elif` och `else` låter programmet välja väg.
- **Algoritm:** en exakt beskrivning, steg för steg, av hur ett problem löses.
- **Pseudokod och flödesschema:** sätt att planera en algoritm innan du skriver kod. [Mer: Problemlösning](material/problemlosning.md)

### Uppgifter

#### jamnt

Skriv `jamnt/jamnt.py` som läser in ett heltal och skriver ut `jämnt` eller `udda`.

```
Skriv ett tal: 7
udda
```

Tips: `%` ger resten vid division. Vad blir `12 % 2`? Och `7 % 2`? Fundera: är 0 jämnt?

#### storst

Skriv `storst/storst.py` som läser in två heltal (ett per rad) och skriver ut det största. Är de lika ska programmet skriva `Lika`.

```
Första talet: 3
Andra talet: 8
8
```

Använd `if`, `elif` och `else`. Funktionen `max()` är inte tillåten den här gången!

#### ja_nej

Skriv `ja_nej/ja_nej.py` som frågar `Gillar du Python?` och svarar:

| Svar | Utskrift |
|---|---|
| `ja` eller `j` | `Vad kul!` |
| `nej` eller `n` | `Synd!` |
| allt annat | `Svara ja eller nej` |

Stora/små bokstäver och mellanslag runt svaret ska inte spela roll: `JA` och `  ja  ` räknas också som ja.

Tips: `.lower()`, `.strip()` och `or`.

#### betyg

Skriv `betyg/betyg.py` som läser in en poäng (0–100) och skriver ut betyget:

| Poäng | 90–100 | 80–89 | 70–79 | 60–69 | 50–59 | 0–49 |
|---|---|---|---|---|---|---|
| **Betyg** | A | B | C | D | E | F |

Under 0 eller över 100: skriv `Ogiltig poäng`.

```
Poäng: 83
B
```

Tänk extra på gränserna: vad ska exakt 50 ge?

### Projekt

Låt programmet göra olika saker beroende på vad användaren svarar. **Rita ett flödesschema** över koden själv. [Så gör du](material/projekt.md)

---

## Del 3: Loopar

Gren: `del3`

### 🎬 [Föreläsning 2: Loops](https://cs50.harvard.edu/python/weeks/2/)

### 📄 [Anteckningar till föreläsning 2](https://cs50.harvard.edu/python/notes/2/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning2`, kör den och se att den fungerar.

### Begrepp

- **Loop** (iteration): kod som upprepas, med `while` (så länge något är sant) eller `for` (för varje sak i en samling).
- **Lista:** flera värden i ordning, `[1, 2, 3]`. Varje värde har ett **index**, med start på 0.
- **Dictionary:** värden som slås upp med en nyckel, `{"namn": "Ada"}`.
- **Debugger:** verktyg som kör koden rad för rad så att du ser vad variablerna innehåller. [Mer: Felsökning](material/felsokning.md)

### Uppgifter

#### rovarsprak

Skriv `rovarsprak/rovarsprak.py` med en **funktion** `rovarsprak(text)` som returnerar texten på rövarspråket: varje konsonant dubbleras med ett `o` emellan (`h` → `hoh`). Vokaler (`a e i o u y å ä ö`), mellanslag och andra tecken lämnas som de är. Versaler behålls (`B` → `BoB`).

```python
rovarsprak("hej")   # "hohejoj"
rovarsprak("Bo")    # "BoBo"
```

Programmet ska också fråga efter en text, men lägg den delen under `if __name__ == "__main__":` så att testerna kan använda din funktion.

```
Text: hej på dig
hohejoj popå dodigog
```

Tips: gå igenom texten tecken för tecken med en `for`-loop och bygg upp en ny sträng.

### Projekt

Lägg till listor och loopar: flera frågor, poäng, eller en meny som visas tills man väljer Avsluta. [Så gör du](material/projekt.md)

---

## Del 4: Felhantering

Gren: `del4`

### 🎬 [Föreläsning 3: Exceptions](https://cs50.harvard.edu/python/weeks/3/)

### 📄 [Anteckningar till föreläsning 3](https://cs50.harvard.edu/python/notes/3/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning3`, kör den och se att den fungerar.

### Begrepp

- **Syntaxfel, exekveringsfel och logiska fel:** programmet går inte att läsa, kraschar medan det körs, eller gör fel sak utan att krascha. [Mer: Felsökning](material/felsokning.md)
- **Undantag** (exception): det Python skapar när något går fel under körningen, t.ex. `ValueError` eller `ZeroDivisionError`.
- **`try`/`except`:** fångar ett undantag så att programmet kan hantera felet i stället för att krascha.
- **Traceback:** felmeddelandet som visar var och varför programmet kraschade. Läs det nerifrån och upp.

### Uppgifter

#### alder

Skriv `alder/alder.py` som frågar efter din ålder och skriver hur gammal du är om 10 år.

```
Ålder: femton
Ålder: 15
Om 10 år är du 25 år.
```

Skriver användaren något som inte är ett heltal, eller ett negativt tal, ska programmet fråga igen. Sista raden ska vara exakt `Om 10 år är du <ålder> år.`

Tips: `while True`, `try`/`except ValueError` och `break`.

#### dela

Skriv `dela/dela.py` som läser in två heltal, en täljare och en nämnare (ett per rad), och skriver ut kvoten med två decimaler.

```
Täljare: 10
Nämnare: 3
3.33
```

- Är nämnaren 0: skriv `Det går inte att dela med noll`.
- Är något av talen inte ett heltal: skriv `Det där är inget heltal`.

Programmet ska inte krascha i något av fallen. Tips: `f"{tal:.2f}"` ger två decimaler. Vilka undantag kan uppstå? Prova att framkalla dem först.

### Projekt

**Försök knäcka ditt eget program.** Skriv konstiga saker, tomma svar, bokstäver där det ska vara tal. Lista allt som kraschar i `projekt/README.md` och laga det. [Så gör du](material/projekt.md)

---

## Del 5: Bibliotek

Gren: `del5`

### 🎬 [Föreläsning 4: Libraries](https://cs50.harvard.edu/python/weeks/4/)

### 📄 [Anteckningar till föreläsning 4](https://cs50.harvard.edu/python/notes/4/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning4`, kör den och se att den fungerar.

### Begrepp

- **Modul och bibliotek:** kod som någon annan har skrivit och som du hämtar in med `import`. Python har ett stort **standardbibliotek** (`random`, `statistics`, `sys` …).
- **Paket och pip:** fler bibliotek installeras från internet med `pip install`. [Mer: Terminalen och Linux](material/terminal-och-linux.md)
- **Kommandoradsargument:** det som skrivs efter programnamnet, `python halsa.py Ada`, och hamnar i listan `sys.argv`.
- **Slumptal:** datorer kan inte slumpa på riktigt. `random` räknar fram tal som *ser* slumpmässiga ut (pseudoslump).
- **API och JSON:** ett sätt för program att hämta data från varandra över internet. [Mer: Webben och API:er](material/webb-och-api.md)

### Uppgifter

Kör programmen i terminalen (**Terminal → New Terminal**), t.ex. `python halsa.py Ada`. Stå i rätt mapp: `cd halsa`.

#### halsa

Skriv `halsa/halsa.py` som hälsar på varje namn som skrivs efter programnamnet, ett per rad.

```
> python halsa.py Ada Bo
Hej, Ada!
Hej, Bo!
```

Skrivs inget namn ska programmet avslutas med `sys.exit("Användning: python halsa.py NAMN ...")`.

#### tarning

Skriv `tarning/tarning.py` med en **funktion** `kasta(antal)` som returnerar en lista med `antal` slumpade tärningskast (heltal 1–6). Programmet frågar hur många tärningar, skriver ut kasten och summan.

```
Antal tärningar: 3
4 1 6
Summa: 11
```

Lägg frågan under `if __name__ == "__main__":` så att testerna kan använda din funktion. Tips: `random.randint`.

#### statistik

Skriv `statistik/statistik.py` som läser in tal (ett per rad, decimaltal tillåtna) tills användaren skriver en tom rad. Skriv sedan ut medelvärdet och medianen med två decimaler.

```
Tal: 1
Tal: 2
Tal: 3
Tal: 10
Tal:
Medel: 4.00
Median: 2.50
```

Använd modulen `statistics`. Vad är skillnaden mellan medel och median? Varför är de så olika här?

### Projekt

Använd ett bibliotek: slump, datum eller ett öppet API från nätet. Kör projektet i **WSL** med en virtuell miljö. [Så gör du](material/projekt.md)

---

## Del 6: Testa din kod

Gren: `del6`

### 🎬 [Föreläsning 5: Unit Tests](https://cs50.harvard.edu/python/weeks/5/)

### 📄 [Anteckningar till föreläsning 5](https://cs50.harvard.edu/python/notes/5/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning5`, kör den och se att den fungerar.

### Begrepp

- **Enhetstest** (unit test): ett litet program som kontrollerar att en funktion ger rätt svar.
- **`assert`:** säger "det här måste vara sant". Är det inte sant misslyckas testet.
- **pytest:** ett verktyg som hittar och kör alla dina tester. Installera med `pip install pytest`.
- **CI** (continuous integration): testerna körs automatiskt vid varje push. Det är precis vad GitHub Actions gör med dina uppgifter.
- **Klient, server och HTTP:** i projektet blir ditt program en server. [Mer: Webben och API:er](material/webb-och-api.md)

### Uppgifter

#### vokaler

Skriv `vokaler/vokaler.py` med en **funktion** `antal_vokaler(text)` som returnerar hur många vokaler (`a e i o u y å ä ö`, stora och små) texten har.

```python
antal_vokaler("Python")   # 2
antal_vokaler("ÅÄÖ")      # 3
```

Skriv också `vokaler/test_vokaler.py` med **egna tester** för pytest:

```python
from vokaler import antal_vokaler


def test_sma_bokstaver():
    assert antal_vokaler("hej") == 1
```

Kör dina tester i terminalen: `cd vokaler`, sedan `python -m pytest test_vokaler.py`.

GitHub kontrollerar både din funktion **och dina tester**: testerna ska upptäcka felaktiga versioner av funktionen. Fundera på vad som kan gå fel. Stora bokstäver? `å`, `ä` och `ö`? `y`?

### Projekt

Gör om programmet till ett **webb-API med FastAPI**, med några tester. Starta det i WSL och prova det på `/docs`. [Så gör du](material/projekt.md)

---

## Del 7: Filer

Gren: `del7`

### 🎬 [Föreläsning 6: File I/O](https://cs50.harvard.edu/python/weeks/6/)

### 📄 [Anteckningar till föreläsning 6](https://cs50.harvard.edu/python/notes/6/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning6`, kör den och se att den fungerar.

### Begrepp

- **Minne och disk:** variabler finns i minnet (RAM) och försvinner när programmet slutar. Filer sparas på disken och finns kvar. [Mer: Datorn och Python](material/datorn-och-python.md)
- **Sökväg:** var en fil ligger, t.ex. `dagbok.txt` (i samma mapp) eller `/home/ada/data.csv`.
- **`with open(...)`:** öppnar en fil och stänger den automatiskt. `"r"` läser, `"w"` skriver över, `"a"` lägger till sist.
- **CSV:** en textfil med en tabell, där värdena skiljs åt med komma. Kan öppnas i Excel.
- **Server och process:** i projektet kör du din app på en egen server i WSL. [Mer: Projektet](material/projekt.md#din-server-wsl)

### Uppgifter

#### dagbok

Skriv `dagbok/dagbok.py` som frågar efter dagens anteckning, lägger till den sist i filen `dagbok.txt` och sedan skriver ut alla anteckningar numrerade.

```
Dagens anteckning: Andra dagen
1. Första dagen
2. Andra dagen
```

Finns inte `dagbok.txt` ska den skapas. Kör programmet flera gånger. Öppna `dagbok.txt` och titta.

#### elever

Skriv `elever/elever.py` som läser en CSV-fil med kolumnerna `namn`, `klass` och `poang`, och skriver ut eleverna sorterade efter poäng, högst först. Filnamnet ges som kommandoradsargument.

Skapa `elever/klass.csv` att prova med:

```
namn,klass,poang
Bo,TE1B,72
Ada,TE1A,95
Cy,TE1A,88
```

```
> python elever.py klass.csv
Ada (TE1A): 95
Cy (TE1A): 88
Bo (TE1B): 72
```

- Inget filnamn: `sys.exit("Användning: python elever.py FIL")`.
- Filen finns inte: `sys.exit("Filen finns inte")`.

Tips: `csv.DictReader`, och `sorted` med `key=` och `reverse=True`.

### Projekt

Bygg en **webbsida** med Tailwind som använder ditt API. Spara data i en fil så att den finns kvar. **Kör det på din server** i WSL och testa tillgängligheten med Lighthouse. [Så gör du](material/projekt.md)

---

## Del 8: Reguljära uttryck

**Överkurs.** Gren: `del8`

### 🎬 [Föreläsning 7: Regular Expressions](https://cs50.harvard.edu/python/weeks/7/)

### 📄 [Anteckningar till föreläsning 7](https://cs50.harvard.edu/python/notes/7/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning7`, kör den och se att den fungerar.

### Begrepp

- **Reguljärt uttryck** (regex): ett mönster som beskriver hur en text ska se ut, t.ex. `\d{3} ?\d{2}` för ett postnummer.
- **Validering:** att kontrollera att indata har rätt form innan programmet använder den.
- **Kontrollsiffra:** en extra siffra, uträknad från de andra, som avslöjar skrivfel.

### Uppgifter

#### postnummer

Skriv `postnummer/postnummer.py` som frågar efter ett postnummer och skriver `Giltigt` eller `Ogiltigt`.

Ett giltigt postnummer har fem siffror, eventuellt med ett mellanslag efter de tre första (`752 37` eller `75237`). Inget postnummer börjar med 0. Mellanslag runt hela svaret ska inte spela roll.

Tips: `re.fullmatch` och `.strip()`.

#### personnummer

Skriv `personnummer/personnummer.py` med en **funktion** `giltigt(pnr)` som returnerar `True` om `pnr` är ett giltigt personnummer på formen `ÅÅMMDD-XXXX`, annars `False`. Den som fyllt 100 har `+` i stället för `-`.

Sista siffran är en **kontrollsiffra** enligt Luhn-algoritmen:

1. Ta de tio siffrorna (utan `-`).
2. Multiplicera varannan siffra med 2, med början på den första: 2, 1, 2, 1 …
3. Blir en produkt tvåsiffrig, lägg ihop dess siffror (`14` → `1 + 4 = 5`).
4. Summera allt. Är summan delbar med 10 är numret giltigt.

```python
giltigt("811218-9876")   # True (ett fiktivt nummer)
giltigt("811218-9875")   # False
```

Lägg frågan under `if __name__ == "__main__":`.

---

## Del 9: Objektorienterad programmering

**Överkurs.** Gren: `del9`

### 🎬 [Föreläsning 8: Object-Oriented Programming](https://cs50.harvard.edu/python/weeks/8/)

### 📄 [Anteckningar till föreläsning 8](https://cs50.harvard.edu/python/notes/8/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning8`, kör den och se att den fungerar.

### Begrepp

- **Klass:** en ritning för en sorts sak, t.ex. `Konto`.
- **Objekt:** en sak gjord efter ritningen, t.ex. Adas konto. En klass kan ge många objekt.
- **Attribut:** värden som hör till objektet, t.ex. `saldo`.
- **Metod:** en funktion som hör till objektet, t.ex. `ta_ut()`.
- **Inkapsling:** objektet vaktar sina egna värden, så att saldot inte kan bli fel av misstag.

### Uppgifter

#### konto

Skriv `konto/konto.py` med en **klass** `Konto`:

- `Konto("Ada")` skapar ett konto med attributen `agare` (`"Ada"`) och `saldo` (`0`).
- `satt_in(belopp)` ökar saldot.
- `ta_ut(belopp)` minskar saldot.
- Ett belopp som inte är större än 0, eller ett uttag större än saldot, ska ge `ValueError`. Saldot ska då inte ändras.
- `str(konto)` ger t.ex. `Ada: 150 kr`.

```python
konto = Konto("Ada")
konto.satt_in(200)
konto.ta_ut(50)
print(konto)          # Ada: 150 kr
konto.ta_ut(1000)     # ValueError
```

---

## Del 10: Mer Python

**Överkurs.** Gren: `del10`

### 🎬 [Föreläsning 9: Et Cetera](https://cs50.harvard.edu/python/weeks/9/)

### 📄 [Anteckningar till föreläsning 9](https://cs50.harvard.edu/python/notes/9/)

> [!IMPORTANT]
> **Koda med!** Titta på videon eller läs anteckningarna. Pausa vid varje kodexempel, skriv koden själv i mappen `forelasning9`, kör den och se att den fungerar.

### Begrepp

- **Mängd** (`set`): en samling utan dubbletter.
- **Comprehension:** ett kort sätt att bygga en lista eller dictionary, t.ex. `[x * 2 for x in tal]`.
- **`lambda`:** en liten namnlös funktion, ofta som `key=` vid sortering.
- **Typannotering:** `def halsa(namn: str) -> str:` visar vilka typer funktionen tar och ger. Du har redan sett det i FastAPI.

### Uppgifter

#### ordfrekvens

Skriv `ordfrekvens/ordfrekvens.py` med en **funktion** `vanligaste(text, n)` som returnerar en lista med de `n` vanligaste orden i texten, som tupler `(ord, antal)`.

- Ord jämförs med små bokstäver: `Hej` och `hej` är samma ord.
- Skiljetecken runt orden ignoreras: `ja,` och `ja!` räknas som `ja`.
- Vid lika antal kommer orden i bokstavsordning.

```python
vanligaste("Ja, ja! Nej? ja.", 2)   # [("ja", 3), ("nej", 1)]
```

Tips: en dictionary för att räkna, `string.punctuation`, och `sorted` med en `lambda` som sorterar på två saker.

### Projekt

Överkurs: validera inmatning med regex, organisera koden i klasser, eller lägg till något eget som du vill lära dig. [Så gör du](material/projekt.md)

---

[Hjälp och vanliga problem](info/hjalp.md) · [För lärare](info/larare.md) · [Kursplan](info/kursplan.md)

Föreläsningar och Notes: [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/) (Harvard University), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Uppgifterna är egna.
