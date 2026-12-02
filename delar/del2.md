# Del 2: Villkor

[← Startsidan](../README.md) · [Hjälp](../hjalp.md)

I den här delen lär du dig låta programmet välja olika vägar med `if`, `elif` och `else`, och jämföra värden.

Har du inte gjort [Kom igång](../kom-igang.md) än? Gör det först.

## Steg 1: Skapa en gren för delen

Du gör varje del i en egen gren. Öppna mappen `prog1` i VS Code och skriv i terminalen, en rad i taget:

```
cd ~/prog1
git switch main
git pull
git switch -c del2
```

Nu står du i grenen `del2`. Allt du gör i den här delen hamnar där.

> Har du redan skapat grenen och vill fortsätta jobba? Skriv `git switch del2` i stället för den sista raden.

## Steg 2: Titta på föreläsningen och koda med

🎬 **[Föreläsning 1: Conditionals](https://cs50.harvard.edu/python/weeks/1/)**

📄 **[Notes 1](https://cs50.harvard.edu/python/notes/1/)**: skriven sammanfattning med all kod från föreläsningen.

> ⚠️ **VIKTIGT:** Pausa videon varje gång föreläsaren skriver kod. **Skriv samma kod själv** i VS Code, kör den och kontrollera att den fungerar. Det är så du lär dig. Se [Kom igång](../kom-igang.md#7-viktigt-koda-med-föreläsaren) om du är osäker på hur.

Spara din övningskod i en egen mapp i ditt repo:

```
cd ~/prog1
mkdir forelasning1
cd forelasning1
```

## Steg 3: Gör uppgifterna

Gör dem i ordning. Klicka på uppgiften för att läsa den. Varje uppgift är klar när den är grön i testerna på GitHub.

1. **[jamnt](../jamnt/README.md)**: Är talet jämnt eller udda?
2. **[storst](../storst/README.md)**: Vilket tal är störst?
3. **[ja_nej](../ja_nej/README.md)**: Svara på ja eller nej
4. **[betyg](../betyg/README.md)**: Räkna ut betyget från poäng

**Gör en commit** varje gång något fungerar:

```
git add -A
git commit -m "Beskriv vad du har gjort"
```

Skriv ett kort meddelande om vad du har gjort, till exempel `git commit -m "hej klar"`.

**Pusha för att testa.** När en uppgift känns klar skickar du dina commits till GitHub:

```
git push -u origin del2
```

Varje gång du pushar kör GitHub testerna automatiskt. Resultatet ser du på fliken **Actions** i ditt repo efter ungefär en minut: grön bock ✓ eller rött kryss ✗. Klicka på det för att se vilka tester som gick igenom. Rött? Rätta, committa och pusha igen.

## Steg 4: Lämna in

När **alla** uppgifter i delen är gröna och pushade lämnar du in genom att öppna en **pull request**.

1. **Öppna ditt repo** på `github.com/DITTNAMN/prog1`.
2. **Klicka på den gröna knappen Compare & pull request** i den gula rutan. Syns den inte: klicka på fliken **Pull requests** → **New pull request**, välj `del2` i rutan **compare** och klicka **Create pull request**.
3. **Skriv titeln `Del 2`** och klicka **Create pull request**.
4. **Begär granskning:** klicka på **Reviewers** till höger och välj **mg-edu**.
5. **Kontrollera testerna:** längst ner i din pull request står det **All checks have passed** med en grön bock. Står det rött: klicka på **Details** för att se vad som är fel, rätta, och committa och pusha igen. Din pull request uppdateras automatiskt.
6. **Lämna in i Classroom:** kopiera adressen till din pull request från webbläsarens adressfält. Öppna uppgiften **"Del 2"** i Google Classroom, klicka **Lägg till eller skapa → Länk**, klistra in adressen och klicka **Lämna in**.

Har du kört fast på någon uppgift? Lämna in ändå, och skriv i din pull request var du fastnade.

## Steg 5: Läs feedbacken

Läraren svarar i din pull request. Du får ett mejl från GitHub när det har hänt.

- **Kommentarer eller "Changes requested":** läs kommentarerna, rätta koden i grenen `del2` (har du hunnit byta gren: skriv `git switch del2` först), och committa och pusha igen. Svara gärna på kommentarerna.
- **"Approved":** bra jobbat! Klicka på **Merge pull request** → **Confirm merge**. Nu är delen klar.

## Checklista

- [ ] Skapat grenen `del2`
- [ ] Tittat på föreläsningen och kodat med
- [ ] jamnt
- [ ] storst
- [ ] ja_nej
- [ ] betyg
- [ ] Pushat allt, och alla tester på GitHub är gröna
- [ ] Öppnat en pull request och begärt granskning av läraren
- [ ] Lämnat in länken i Classroom
- [ ] Fått "Approved" och mergat

👉 **Nästa: [Del 3](del3.md).** Du behöver inte vänta på lärarens svar innan du börjar.
