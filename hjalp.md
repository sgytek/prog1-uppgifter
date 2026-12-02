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
| cs50.dev laddar inte | Ladda om sidan. Hjälper inte det, logga ut och in igen. |

## Problem med git och GitHub

| Problem | Lösning |
|---|---|
| `fatal: not a git repository` | Du står inte i ditt repo. Skriv `cd` och sedan `cd prog1`. |
| `Author identity unknown` eller `Please tell me who you are` | Kör `git config --global user.name "Ditt Namn"` och `git config --global user.email "din@epost.se"` (samma e-post som på GitHub). Försök sedan igen. |
| `nothing to commit, working tree clean` | Allt är redan sparat, eller så har du skrivit koden utanför `prog1`. Skriv `ls` i `prog1` och kolla att dina mappar finns där. |
| `Your local changes ... would be overwritten` när du byter gren | Spara först: `git add .`, `git commit -m "sparar"`, och byt gren igen. |
| `fatal: a branch named 'del1' already exists` | Grenen finns redan. Skriv `git switch del1` (utan `-c`). |
| `Authentication failed`, `Permission denied` eller `403` vid push | Kolla att du är inloggad på cs50.dev med samma GitHub-konto som äger repot. Fungerar det ändå inte, säg till läraren. |
| Grönt i check50 men rött kryss ✗ på GitHub | Har du pushat allt? Skriv `git status`. Kolla också att mappen och filen heter exakt som uppgiften och ligger direkt i `prog1`. Klicka på krysset → **Details** för att se vad som gick fel. |
| Ingen grön knapp "Compare & pull request" | Gå till fliken **Pull requests** → **New pull request** och välj din gren i rutan **compare**. |
| Kan inte välja läraren som reviewer | Läraren har inte accepterat inbjudan än. Vänta, eller påminn läraren. |
| Jag gjorde fel på en del som redan är inlämnad | Skriv `git switch del1` (byt mot rätt del), rätta, committa och pusha. Din pull request uppdateras automatiskt. |
