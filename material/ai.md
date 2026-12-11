# Att programmera med AI

[← Startsidan](../README.md)

I kursen använder vi **GitHub Copilot**, en AI som finns inbyggd i VS Code. Som elev får du den gratis genom **GitHub Copilot Student**. Läraren visar hur du aktiverar den.

I kursen använder du Copilot på två sätt:

- **Samtal i chatten** (**Copilot Chat**): i föreläsningar och uppgifter är det **det enda sättet**. Copilot är din lärare, handledare och kursguide.
- **Agentläget i projekten:** där får Copilot skapa och ändra filer och skriva kod utifrån det du ber om.

Allt fler programmerare arbetar med AI. Den skriver mycket av koden, men människan bestämmer vad som ska byggas, läser och förstår koden och tar ansvar för att den fungerar. Därför tränar kursen både att skriva kod själv och att läsa och förstå kod som någon annan har skrivit.

## När får du använda vad?

| | Samtal i chatten | Låta Copilot skriva kod |
|---|---|---|
| **Föreläsningar och uppgifter** | ✅ Rekommenderas | ❌ Du skriver all kod själv |
| **Projekten** | ✅ | ✅ Men du ska förstå allt |
| **Proven** | ❌ | ❌ |

**Uppgifterna** är där du lär dig programmera. Det lär du dig bara genom att skriva koden själv, med egna fingrar, och göra egna fel.

**Kodförslagen är avstängda.** Copilot kan annars föreslå kod medan du skriver (*inline suggestions*), och då är det inte din kod längre. I ditt repo är de avstängda i `.vscode/settings.json`. Ändra inte den filen.

## Samtalet: lärare, handledare och kursguide

Ditt repo har instruktioner till Copilot i `.github/copilot-instructions.md`, en kopia av kursens instruktioner i `kurs/README.md` och anteckningarna till föreläsningarna i `notes/`. Därför kan Copilot hela kursen. Ändra inte filerna.

**Välj modellen Copilot Fusion** längst ner i chattrutan. Den väljer själv en modell som klarar att undervisa och följa kursens instruktioner. Enklare modeller, som MAI Flash, är snabba men missar ofta instruktionerna: de kan hoppa över frågorna, svara för kort eller skriva kod som de inte borde.

- **Lärare:** "Föreläsning 1", och nästa gång bara "Fortsätt". Copilot går igenom anteckningarna med dig, visar föreläsningens kodexempel och låter dig skriva dem själv i `scratch.py` och köra dem. Den länkar till video och anteckningar. Låt det senaste exemplet ligga kvar i `scratch.py`, så ser Copilot var du är när du fortsätter. Be om **enklare förklaringar** eller **mer detaljer** när du vill, så håller den den nivån.
- **Handledare:** i uppgifterna ger Copilot förklaringar, frågor, ledtrådar och kodexempel i ett annat sammanhang, men aldrig lösningen eller rättade versioner av din kod. Fråga "Hur kan jag börja?" så hjälper den dig att förstå uppgiften och dela upp den i steg.
- **Kursguide:** allt praktiskt får du **exakta** svar på: vilken uppgift som är nästa, vad en uppgift går ut på (texten visas i chatten, med länk till originalet), om dina mappar och filer heter rätt och ligger rätt, och hur du skapar en gren, gör en pull request eller mergar. I agentläget kan den också skapa mappen och den tomma filen till en uppgift, eller flytta en fil som ligger fel. Koden skriver du själv.

**Copilot berättar vad den gör.** När Copilot gör något åt dig i agentläget säger den exakt vilka filer och mappar den skapade, ändrade eller flyttade, vilka kommandon den körde och vad du ska göra sedan. Förstår du inte något: fråga.

Använder du vanliga chatten (*Ask*) i stället för agentläget: skriv `#codebase` i frågan så att Copilot söker i repot.

## Bra frågor till Copilot

Var är jag, och hur gör jag?

- "Vad är min nästa uppgift?"
- "Visa uppgiften `faces`."
- "Ligger mina filer rätt?"
- "Hur skapar jag grenen för projekt 1?" · "Hur mergar jag min pull request?"

Bygga vidare på en uppgift (valfritt, i till exempel `einstein_v2.py`):

- "Hur kan jag göra mitt program snyggare? Finns det något paket som passar?"
- "Hur installerar jag `rich`, och hur skriver man ut en tabell med det?"

I en utbyggnad är Copilot mer konkret: den föreslår idéer och paket och visar hur de används. Koden skriver du fortfarande själv.

Lära och förstå:

- "Föreläsning 2" · "Fortsätt"
- "Förklara enklare." · "Ge mig mer detaljer om vad som händer i datorn."
- "Hur kan jag börja lösa den här uppgiften?"
- "Vad betyder det här felmeddelandet?" (klistra in det)
- "Förklara vad `range(1, 10, 2)` gör."
- "Mitt program skriver 3.5 men jag vill ha 3.50. Ge mig en ledtråd."
- "Vad är skillnaden mellan `return` och `print`?"

Ge gärna sammanhang: vilken uppgift du jobbar med, vad du har provat och vad som händer.

## Copilot i projekten

I projekten får Copilot skriva kod åt dig, till exempel i agentläget i chatten. Det gör att du kan bygga mer än du själv kunde skriva från grunden. Men det är inte hur avancerat programmet blir som bedöms, utan **att du förstår koden och kan förklara dina val**. Se [Redovisning](projekt.md#redovisning).

Så arbetar du:

1. **Bestäm själv vad du vill bygga** innan du ber om kod. Skriv det kort i `project/README.md`.
2. **Be om små steg.** "Lägg till att man kan välja svårighetsgrad" fungerar bättre än "gör hela spelet".
3. **Läs koden Copilot skrev.** Förstår du inte en rad: fråga vad den gör, eller slå upp den. Du behöver inte förstå all kod, men du ska kunna förklara programmets flöde och en del av koden ingående.
4. **Kör och testa** efter varje steg. Copilot har ofta fel, med full säkerhet.
5. **Välj.** Fråga efter flera sätt att lösa något, och välj ett. Säg nej till förslag du inte vill ha. Det är dina val som visar att du förstår.
6. **Ändra själv.** Gör egna ändringar i koden. Det är bästa sättet att se om du förstått den.
7. **Commit efter varje steg som fungerar.** Blir nästa steg fel kan du gå tillbaka.
8. **Prova vilda idéer i en experimentgren.** Blir det bra mergar du in det, annars slänger du grenen. [Så gör du](projekt.md#prova-något-vilt-en-experimentgren)

Fler tips om strategi och hur du styr AIn: [Projekt 1](projekt.md#strategi-önskelista-kärna-en-funktion-i-taget).

## Bra att veta

- **AI kan hitta på saker:** funktioner som inte finns, bibliotek med fel namn, fakta som inte stämmer.
- **Det är din kod.** Du ansvarar för allt du pushar, oavsett vem som skrev det.
- **Lämna aldrig ut hemligheter** som lösenord eller API-nycklar i chatten eller i koden du pushar.
- Mer om ansvar och upphovsrätt: [Programmering och samhället](samhalle-och-etik.md).
