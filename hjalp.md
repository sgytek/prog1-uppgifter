# Hjälp

[← Tillbaka till startsidan](README.md)

## Har du kört fast? Testa i den här ordningen

1. **Läs felmeddelandet noga**, både från Python och från testerna på GitHub. Oftast står svaret där.
2. **Kolla tabellerna** nedan.
3. **Fråga CS50 Duck** på [cs50.ai](https://cs50.ai), en AI-handledare som hör till föreläsningarna. Logga in med GitHub. Ankan förklarar och ger ledtrådar, men skriver inte lösningen åt dig. Den förstår svenska, men svarar bäst på engelska. Bra frågor att ställa:
   - "Vad betyder det här felmeddelandet?" (klistra in felet)
   - "Varför skriver mitt program ut 910 i stället för 19?" (klistra in din kod)
   - "Förklara vad `%` gör i Python."

   Ankan har inte sett våra uppgifter. Kopiera in uppgiftstexten om den behöver veta vad du ska göra. Kom ihåg: du ska kunna förklara all kod du lämnar in.
4. **Fråga en klasskompis eller läraren.** Prata gärna om hur man tänker, men skriv din egen kod.

## Installation och VS Code

| Problem | Lösning |
|---|---|
| `python` öppnar Microsoft Store, eller `'python' is not recognized` | Python är inte installerat, eller så glömde du kryssa i **Add python.exe to PATH**. Kör installationen från [python.org](https://www.python.org/downloads/) igen och välj **Modify** eller installera om med krysset. Stäng VS Code helt och öppna igen. |
| `command not found: python` på Mac | Skriv `python3` i stället. |
| `'git' is not recognized` eller `'code' is not recognized` | Stäng VS Code helt och öppna igen efter installationen. Hjälper inte det: installera programmet igen. |
| Terminalen syns inte | Menyn **Terminal → New Terminal**. |
| Jag hittar inte mina filer i VS Code | Du har inte öppnat rätt mapp. **File → Open Folder** och välj `prog1` i din hemmapp. |

## Vanliga problem

| Problem | Lösning |
|---|---|
| `can't open file 'hej.py'` eller `No such file or directory` | Du står i fel mapp eller filen heter något annat. Skriv `ls` för att se vad som finns där du står, och `cd ~/prog1/hej` för att gå till rätt mapp. |
| Programmet står bara still | Det väntar på att du skriver något. Skriv ett värde och tryck Enter. Vill du avbryta: tryck **Ctrl + C**. |
| Ändringen syns inte när jag kör programmet | Du har inte sparat filen. Tryck **Ctrl + S** (Mac: **Cmd + S**). En vit prick på flikens namn betyder att filen inte är sparad. |
| `NameError`, `SyntaxError`, `IndentationError` | Läs vilken rad felet gäller (`line 3`). Kolla stavning, kolon `:` efter `if`/`else`, och att indraget är rätt. |
| Allt ser rätt ut men testet blir rött | Titta noga på stavning, stora/små bokstäver, mellanslag och skiljetecken i det testet väntade sig. |

## Testerna på GitHub

| Problem | Lösning |
|---|---|
| Hur ser jag vad som är fel? | Fliken **Actions** i ditt repo → klicka på din senaste push. Sammanfattningen visar ✅ eller ❌ för varje test. Mer detaljer: klicka på **tester** till vänster och öppna steget **Kör testerna**. |
| Ingen ny körning under Actions | Har du pushat? Skriv `git status`. Står det `Your branch is ahead`: kör `git push`. Glömde du `git commit`? Då finns inget nytt att pusha. |
| Programmet fungerar hos mig men testet blir rött | Har du sparat filen, gjort `git add -A`, `git commit` och `git push`? Kolla också att mappen och filen heter exakt som uppgiften och ligger direkt i `prog1`. |
| "Hittade inga uppgiftsmappar att testa" | Mappen heter fel eller ligger i fel mapp. Den ska ligga direkt i `prog1` och heta exakt som uppgiften, med små bokstäver. |
| En uppgift jag inte har gjort klart blir röd | Alla uppgiftsmappar som finns i grenen testas. Det är okej medan du jobbar. Innan du lämnar in ska alla vara gröna, eller så skriver du i din pull request var du har fastnat. |

## Problem med git och GitHub

| Problem | Lösning |
|---|---|
| `fatal: not a git repository` | Du står inte i ditt repo. Skriv `cd ~/prog1`. |
| `Author identity unknown` eller `Please tell me who you are` | Kör `git config --global user.name "Ditt Namn"` och `git config --global user.email "din@epost.se"` (samma e-post som på GitHub). Försök sedan igen. |
| `nothing to commit, working tree clean` | Allt är redan sparat, eller så har du skrivit koden utanför `prog1`. Skriv `ls ~/prog1` och kolla att dina mappar finns där. |
| `Your local changes ... would be overwritten` när du byter gren | Spara först: `git add -A`, `git commit -m "sparar"`, och byt gren igen. |
| `fatal: a branch named 'del1' already exists` | Grenen finns redan. Skriv `git switch del1` (utan `-c`). |
| Webbläsaren öppnas och vill att jag loggar in på GitHub | Det är normalt första gången. Logga in med kontot som äger repot och godkänn. |
| `Authentication failed`, `Permission denied`, `403` eller `Repository not found` | Du är inloggad med fel GitHub-konto, eller så har du skrivit fel namn i `git clone`. Kolla att adressen är `github.com/DITTNAMN/prog1`. Fungerar det ändå inte, säg till läraren. |
| Ingen grön knapp "Compare & pull request" | Gå till fliken **Pull requests** → **New pull request** och välj din gren i rutan **compare**. |
| Kan inte välja läraren som reviewer | Läraren har inte accepterat inbjudan än. Vänta, eller påminn läraren. |
| Jag gjorde fel på en del som redan är inlämnad | Skriv `git switch del1` (byt mot rätt del), rätta, committa och pusha. Din pull request uppdateras automatiskt. |
