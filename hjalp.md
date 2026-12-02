# Hjälp

[← Tillbaka till startsidan](README.md)

## Har du kört fast? Testa i den här ordningen

1. **Läs felmeddelandet noga**, både från Python och från check50. Oftast står svaret där.
2. **Kolla tabellen "Vanliga problem"** nedan.
3. **Fråga CS50 Duck**, den AI-handledare som finns inbyggd i cs50.dev. Klicka på ankan i menyraden längst till vänster. Ankan förklarar och ger ledtrådar, men skriver inte lösningen åt dig. Den förstår svenska, men svarar bäst på engelska. Bra frågor att ställa:
   - "Vad betyder det här felmeddelandet?" (klistra in felet)
   - "Varför skriver mitt program ut 910 i stället för 19?" (klistra in din kod)
   - "Förklara vad `%` gör i Python."

   Ankan har inte sett våra uppgifter. Kopiera in uppgiftstexten om den behöver veta vad du ska göra. Kom ihåg: du ska kunna förklara all kod du lämnar in.
4. **Fråga en klasskompis eller läraren.** Prata gärna om hur man tänker, men skriv din egen kod.

## Vanliga problem

| Problem | Lösning |
|---|---|
| `can't open file 'hej.py'` eller `hej.py finns` blir rött | Du står i fel mapp eller filen heter något annat. Skriv `ls` för att se vad som finns där du står, och `cd ~/hej` för att gå till rätt mapp. |
| check50 ber dig logga in eller skicka in koden | Du har glömt `--local`. Skriv kommandot exakt som det står. |
| `No such file or directory` när du kör `cd hej` | Mappen finns inte än, eller så står du redan i den. Skriv `cd` först och försök igen. |
| Programmet står bara still | Det väntar på att du skriver något. Skriv ett värde och tryck Enter. Vill du avbryta: tryck **Ctrl + C**. |
| `NameError`, `SyntaxError`, `IndentationError` | Läs vilken rad felet gäller (`line 3`). Kolla stavning, kolon `:` efter `if`/`else`, och att indraget är rätt. |
| Allt ser rätt ut men testet blir rött | Titta noga på stavning, stora/små bokstäver, mellanslag och skiljetecken i det testet väntade sig. |
| `zip: command not found` eller zip-filen syns inte | Skriv `cd` först så att du står i startmappen, och försök igen. Fungerar det ändå inte, säg till läraren. |
| cs50.dev laddar inte | Ladda om sidan. Hjälper inte det, logga ut och in igen. |
