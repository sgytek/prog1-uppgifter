# Att programmera med AI

[← Startsidan](../README.md)

I kursen använder vi **GitHub Copilot**, en AI som finns inbyggd i VS Code. Som elev får du den gratis genom **GitHub Copilot Student**. Läraren visar hur du aktiverar den.

Copilot kan två saker:

- **Svara på frågor** i chatten (**Copilot Chat**): förklara ett felmeddelande, ett begrepp eller vad en rad kod gör.
- **Skriva kod:** föreslå kod medan du skriver, eller, i agentläget, skapa och ändra filer själv utifrån det du ber om.

Allt fler programmerare arbetar med AI. Den skriver mycket av koden, men människan bestämmer vad som ska byggas, läser och förstår koden och tar ansvar för att den fungerar. Därför tränar kursen både att skriva kod själv och att läsa och förstå kod som någon annan har skrivit.

## När får du använda vad?

| | Fråga Copilot | Låta Copilot skriva kod |
|---|---|---|
| **Föreläsningar och uppgifter** | ✅ | ❌ Du skriver all kod själv |
| **Projekten** | ✅ | ✅ Men du ska förstå allt |
| **Proven** | ❌ | ❌ |

**Uppgifterna** är där du lär dig programmera. Det lär du dig bara genom att skriva koden själv, med egna fingrar, och göra egna fel. Använd chatten som en handledare: fråga om det du inte förstår, men be inte om lösningen.

**Copilot är handledare i föreläsningsmapparna.** Ditt repo har en fil, `.github/instructions/uppgifter.instructions.md`, som säger åt Copilot att ge förklaringar, frågor och ledtrådar i stället för färdig kod när du arbetar i en föreläsningsmapp (`lecture0/`, `lecture1/` …) eller i `scratch.py`. Ha uppgiftens fil öppen när du frågar, så vet Copilot att det gäller.

**Copilot kan kursen.** Ditt repo har en kopia av kursens instruktioner i `kurs/README.md`. Fråga Copilot om allt praktiskt, så får du ett exakt svar: vilken uppgift som är nästa, vad en uppgift går ut på, om dina mappar och filer heter rätt och ligger rätt, och hur du gör i GitHub Desktop. Copilot visar uppgiften i chatten och länkar till originalet. I agentläget kan den också skapa mappen och den tomma filen till en uppgift, eller flytta en fil som ligger fel. Koden skriver du själv. Copilot använder också anteckningarna till föreläsningarna, som finns i mappen `notes/` i ditt repo, och hänvisar dig dit. Använder du vanliga chatten i stället för agentläget: skriv `#codebase` i frågan så att Copilot söker i repot. I `project/` gäller inte instruktionen, där hjälper Copilot fullt ut. Ändra inte filen.

**Stäng av kodförslagen** när du gör uppgifter. Annars föreslår Copilot färdig kod medan du skriver, och då är det inte din kod längre. Klicka på Copilot-ikonen längst ner i VS Code och stäng av kodkompletteringen (*completions*). Slå på den igen när du arbetar med projektet.

## Bra frågor till Copilot

Praktiska frågor, där du får exakta svar:

- "Vad är min nästa uppgift?"
- "Visa uppgiften `faces`."
- "Ligger mina filer rätt?"
- "Hur lämnar jag in föreläsning 1?"

Om programmeringen: be om förklaringar och ledtrådar, inte lösningar:

- "Vad betyder det här felmeddelandet?" (klistra in det)
- "Förklara vad `range(1, 10, 2)` gör."
- "Mitt program skriver 3.5 men jag vill ha 3.50. Ge mig en ledtråd, inte koden."
- "Vad är skillnaden mellan `return` och `print`?"
- "Varför blir `0.1 + 0.2` inte `0.3`?"

Ge sammanhang: "Jag går en nybörjarkurs i Python och har bara lärt mig variabler och villkor."

## Copilot i projekten

I projekten får Copilot skriva kod åt dig, till exempel i agentläget i chatten. Det gör att du kan bygga mer än du själv kunde skriva från grunden. Men det är inte hur avancerat programmet blir som bedöms, utan **att du förstår koden och kan förklara dina val**. Se [Redovisning](projekt.md#redovisning).

Så arbetar du:

1. **Bestäm själv vad du vill bygga** innan du ber om kod. Skriv det kort i `project/README.md`.
2. **Be om små steg.** "Lägg till att man kan välja svårighetsgrad" fungerar bättre än "gör hela spelet".
3. **Läs koden Copilot skrev.** Förstår du inte en rad: fråga vad den gör, eller slå upp den. Kod du inte förstår kan du inte redovisa.
4. **Kör och testa** efter varje steg. Copilot har ofta fel, med full säkerhet.
5. **Välj.** Fråga efter flera sätt att lösa något, och välj ett. Säg nej till förslag du inte vill ha. Det är dina val som visar att du förstår.
6. **Ändra själv.** Gör egna ändringar i koden. Det är bästa sättet att se om du förstått den.
7. **Commit efter varje steg som fungerar.** Blir nästa steg fel kan du gå tillbaka.

## Bra att veta

- **AI kan hitta på saker:** funktioner som inte finns, bibliotek med fel namn, fakta som inte stämmer.
- **Det är din kod.** Du ansvarar för allt du pushar, oavsett vem som skrev det.
- **Lämna aldrig ut hemligheter** som lösenord eller API-nycklar i chatten eller i koden du pushar.
- Mer om ansvar och upphovsrätt: [Programmering och samhället](samhalle-och-etik.md).
