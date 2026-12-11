# Projektet

[← Startsidan](../README.md)

Efter var och en av kursens tre delar arbetar du med ett **eget projekt**, med hjälp av GitHub Copilot. Här får Copilot skriva kod, så du kan bygga mer än du skulle hinna själv.

Det som bedöms är inte hur avancerat programmet är, utan **att du kan läsa och förstå koden och förklara dina val**. Du behöver inte förstå all kod i projektet, men du ska kunna ge en **övergripande förklaring av programmets flöde** och en **ingående förklaring av en del av koden** som du väljer. Se [Redovisning](#redovisning). Läs också [Att programmera med AI](ai.md).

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

## Projekt 1: din egen version

Gör en **egen version av ett program du själv använder**, byggd precis efter din smak. Vad saknar du i programmet i dag? Vad stör dig? Vad skulle du lägga till om det var ditt? Nu är det ditt.

Det får gärna vara mer avancerat än det du har lärt dig hittills, så länge du kan förklara programmets flöde och en del av koden noga. Du blir inte klar med allt, och det ska du inte heller: poängen är att du väljer vad som är viktigast och bygger det först.

### Idéer

| Du använder | Din version kan till exempel |
|---|---|
| **Ett ritprogram** | Rita med musen, byta färg och penselstorlek med tangenter, ångra, spara bilden. Egna penslar: spegelritning, regnbågspensel, stämpel. (`pygame` eller `tkinter`) |
| **Ett schackspel** | Rita brädet och flytta pjäser, kontrollera reglerna, visa möjliga drag. Inbyggd träning: öppningar du övar på, schackproblem med ledtrådar, statistik över dina misstag. (`python-chess` sköter reglerna om du vill fokusera på resten) |
| **Ett program för 3D-utskrift** | Läsa in en STL-fil och visa storlek och volym, räkna ut materialåtgång, tid och kostnad, skala modellen så att den passar din skrivare, varna om den är för stor. (`numpy-stl` eller `trimesh`) |
| **En musikspelare** | Spellistor efter humör, en "spela inte samma låt två gånger i rad"-regel, statistik över vad du lyssnar på mest. |
| **En att göra-lista eller kalender** | Precis de kategorier och påminnelser du vill ha, och ingenting annat. |
| **En träningsapp** | Logga pass, föreslå nästa pass, rita diagram över dina framsteg med `matplotlib`. |
| **Ett spel du gillar** | En egen variant med egna regler, banor och figurer. Bygg din egen idé i samma genre, inte en kopia. |
| **Glosförhör eller quiz** | Frågar oftare om det du svarat fel på, med poäng och topplista. |

Inget av det här passar? Välj ett annat program du använder, eller prata med läraren om din idé.

### Utgå från ett open source-program

Du behöver inte börja från ett tomt dokument. **Open source** betyder att koden är fri att läsa, ändra och dela vidare, enligt en **licens**. Att ta ett sådant program och utveckla det vidare i en egen riktning kallas att **forka** det. Så har många kända program blivit till.

Några som passar, och som har en licens som tillåter det:

| Program | Vad det är | Storlek | Licens |
|---|---|---|---|
| [Paint-Application-Tkinter](https://github.com/harshilanand/Paint-Application-Tkinter) | Ritprogram: färger, sudd, penselstorlek, spara. `tkinter` och `Pillow`. | Liten: en fil, cirka 150 rader | MIT |
| [PyDPainter](https://github.com/mriale/PyDPainter) | Pixelritprogram i stil med 80-talets Deluxe Paint. `pygame`. | Stor | GPL-3.0 |
| [textual-paint](https://github.com/1j01/textual-paint) | Paint i terminalen. | Stor | MIT |
| [PyChess](https://github.com/Caff1982/PyChess) | Schack mot en annan människa eller mot datorn. `pygame`. | Liten: sex filer | MIT |
| [My-PyChess](https://github.com/ankith26/My-PyChess) | Schack med en eller två spelare, och över nätet. `pygame`. | Mellan | MIT |
| [python-chess](https://github.com/niklasf/python-chess) | Inget program utan ett bibliotek som kan alla schackregler. Du bygger ditt eget bräde och din egen träning runt det. | Bibliotek | GPL-3.0 |
| [trimesh](https://github.com/mikedh/trimesh), [numpy-stl](https://github.com/wolph/numpy-stl) | Bibliotek som läser 3D-filer (STL) och räknar ut storlek, volym och mer. Bra grund för ett eget 3D-utskriftsprogram. | Bibliotek | MIT, BSD |

Hittar du ett annat: sök på GitHub, till exempel `chess pygame` eller `paint tkinter`, och be AIn hjälpa dig bedöma det. AIn kan hitta på program som inte finns, så öppna alltid länken och kontrollera.

**Välj klokt**

- **Licensen:** titta efter filen `LICENSE`. MIT och BSD: du får göra nästan vad du vill, men behåll licensfilen och upphovspersonens namn. GPL: du får ändra, men ditt program måste också vara GPL om du delar det. **Ingen licens: då är det inte open source**, och du får inte kopiera koden. Mer om licenser i [Programmering och samhället](samhalle-och-etik.md#upphovsrätt-och-licenser).
- **Storleken:** börja hellre med ett litet program. Du ska kunna förklara hur programmet flyter i stora drag, och en del av koden noga. Ett litet program som du gör till ditt eget är bättre än ett stort som du inte hittar i.
- **Att det fungerar:** ladda bara ner kod från program som många använder eller som du kan läsa igenom. Kod du kör kan göra vad som helst på din dator.

**Så gör du**

I kursen ligger projektet i mappen `project/` och lämnas in som en pull request. Därför använder du inte GitHub-knappen **Fork**, som gör ett helt eget repo. Du lägger koden i `project/` i stället:

1. På programmets sida på GitHub: **Code → Download ZIP**. Packa upp den.
2. Kopiera filerna, **med `LICENSE`**, till `project/` i din gren `project1`.
3. Skriv i `project/README.md` var koden kommer ifrån: namn, länk och licens.
4. Kör programmet och se att det fungerar. Behövs bibliotek: skriv dem i `project/requirements.txt` (se [Bibliotek i projektet](#bibliotek-i-projektet)).
5. **Committa originalet innan du ändrar något**, till exempel med texten "Original från PyChess". Då syns allt du själv har gjort som ändringar efter den committen, både för dig och för läraren.
6. Läs koden med AIn: "Förklara hur det här programmet är uppbyggt. Vilken fil gör vad?" Skriv sedan din önskelista som vanligt, och börja bygga.

Vid redovisningen förklarar du främst det du har lagt till och ändrat, men du ska också kunna berätta hur originalet är uppbyggt där du har ändrat.

### Strategi: önskelista, kärna, en funktion i taget

**1. Skriv en önskelista.** Skriv i `project/README.md` allt du skulle vilja att programmet kan. Var inte blygsam. Dela sedan upp listan:

- **Kärnan:** det minsta som gör att programmet går att köra och använda. Utan det finns inget program.
- **Måste ha:** det du verkligen vill ha.
- **Drömmar:** coolt, men bara om tiden räcker.

**2. Bygg kärnan först.** Ett program som kör, även om det är fult och kan lite, är bättre än ett halvfärdigt stort. Exempel:

| Program | Kärnan | Sedan, till exempel |
|---|---|---|
| Ritprogram | Ett fönster där du ritar med musen. | Färger → penselstorlek → spara → ångra → egna penslar |
| Schack | Brädet ritas och du kan flytta pjäser, utan regler. | Lagliga drag → schack och matt → schackproblem → träning på dina misstag |
| 3D-utskrift | Läs in en STL-fil och skriv ut storleken. | Volym och vikt → kostnad och tid → skala till din skrivare → spara en ny fil |

**3. En funktion i taget.** Välj nästa funktion från listan: det som andra funktioner bygger på först (du kan inte ångra innan du kan rita), annars det du vill ha mest. Bygg den, kör, testa och committa. Kryssa av den i listan. Ta sedan nästa.

**4. Låt listan ändras.** Du kommer på nya saker och stryker andra. Det är bra. Skriv kort i README varför du ändrade dig: det är precis de valen du redovisar.

### Styr AIn till bra resultat

AIn skriver snabbt, men det är du som bestämmer. Så får du bättre kod:

- **Planera innan kod.** "Jag vill lägga till ångra i mitt ritprogram. Föreslå två sätt att göra det, och skriv ingen kod än." Välj sedan ett sätt.
- **Ge den din plan.** Be AIn läsa `project/README.md` med önskelistan, så vet den vad du bygger och vad som är nästa steg.
- **Be om små steg.** "Lägg till att man byter färg med tangenterna 1–5" fungerar mycket bättre än "gör hela ritprogrammet".
- **Säg vad du kan.** "Använd bara det vi gått igenom, plus `pygame`" eller "Förklara den här funktionen enklare" ger kod som du kan redovisa.
- **Ge sammanhang när något är fel:** vad du gjorde, vad du väntade dig, vad som hände, och hela felmeddelandet.
- **Läs, kör och testa** efter varje steg. AIn har ofta fel, med full säkerhet.
- **Säg nej.** Är förslaget för krångligt eller inte vad du ville: be om ett annat. Lappar AIn och lappar utan att det blir bättre: gå tillbaka till senaste commit och be om en enklare lösning.
- **Commit efter varje steg som fungerar.** Då kan du alltid gå tillbaka.

Mer om det här: [Att programmera med AI](ai.md#copilot-i-projekten).

### Prova något vilt: en experimentgren

Vill du prova något du inte vet om det fungerar, till exempel en datormotståndare i schacket eller ett helt nytt sätt att rita: gör det i en egen **experimentgren**. Blir det bra tar du in det i projektet. Blir det inte bra slänger du grenen, och projektet är som innan. Programmerare jobbar precis så.

1. **Committa** allt i `project1` först.
2. **Current branch → New branch** → till exempel `project1-ai-motstandare`, och välj att utgå från `project1`.
3. Arbeta och committa som vanligt i experimentgrenen.
4. **Blev det bra?** Byt till `project1` (**Current branch**). Välj **Branch → Merge into current branch…** → experimentgrenen → **Merge**. Push.
5. **Blev det inte bra?** Byt till `project1` och fortsätt där. Vill du städa: **Branch → Delete…** på experimentgrenen.

Är det bara en liten sak du vill prova: committa först, prova, och ångra med **Discard changes** i GitHub Desktop om det inte blev bra. Fråga AIn: "Jag vill prova X. Hur gör jag en experimentgren?"

Ett experiment du slängde är också något att redovisa: vad provade du, och varför valde du bort det?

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

Varje projektsteg redovisas i ett kort samtal med läraren, vid datorn. Du behöver inte ha byggt något stort, och du behöver inte förstå all kod. Du ska kunna ge en **övergripande förklaring av programmets flöde** och en **ingående förklaring av en utvald del** av koden. Du ska visa att du **kan läsa kod, förstå den och göra medvetna val**. Det är just det programmerare gör mest när AI skriver mycket av koden.

### Förbered

Skriv under rubriken **Mina val** i `project/README.md`:

- **Vad programmet gör**, i några meningar.
- **Programmets flöde**, i stora drag: vad händer när programmet startar, vilka delar finns och hur hänger de ihop? Rita gärna ett [flödesschema](problemlosning.md) över hela programmet.
- **Din önskelista:** vad du byggde, i vilken ordning och varför. Vad blev kvar?
- **En utvald del av koden som du kan förklara ingående**, till exempel en funktion eller en loop.
- **Minst två val du gjorde.** Vad bad du Copilot om? Vilka förslag tog du, ändrade eller sa nej till, och varför? Ett experiment du slängde räknas också.
- **Vad som var svårt**, och vad du lärde dig.

### Under redovisningen

1. **Visa programmet** när det körs, och berätta kort vilka funktioner från önskelistan du hann bygga.
2. **Förklara programmets flöde** i stora drag: från start, genom de olika delarna, till slut.
3. **Förklara den del du har valt** ingående, rad för rad, med egna ord. Vad händer om användaren skriver till exempel 0, ingenting eller en bokstav? Följ koden steg för steg.
4. **Läraren pekar på en annan del:** var i flödet hör den hemma, och vad gör den i stora drag? Den behöver du inte kunna rad för rad.
5. **Dina val:** varför löste du det så? Fanns det något annat sätt?
6. **Ändra något på plats**, till exempel en text, en regel eller en gräns, och kör igen.

### Vad läraren tittar efter

| | Läsa och förstå koden | Val |
|---|---|---|
| **E** | Beskriver programmets flöde i stora drag. Förklarar med egna ord vad en enklare del gör, och kan följa koden för ett givet exempel. | Kan berätta vad du bad om och vad du valde. |
| **C** | Förklarar hur delarna hänger ihop, och vad som händer i olika fall, även när något går fel. Gör en ändring på plats. | Motiverar dina val och vad du ändrade i Copilots förslag. |
| **A** | Förklarar även svårare delar och ser brister i koden, till exempel fall som inte hanteras, otydliga namn eller problem för användaren. Gör ändringar självständigt. | Jämför olika lösningar och förklarar varför du valde som du gjorde. |

Läraren tittar också på att projektet har **vuxit med commits efter hand**, och att det är **anpassat till användaren**: tydliga frågor och felmeddelanden, och tillgängligt.
