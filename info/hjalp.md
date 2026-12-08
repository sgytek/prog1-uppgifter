# Hjälp

[← Startsidan](../README.md)

**Kört fast?** Läs felmeddelandet. Kolla listan nedan. Fråga Copilot Chat i VS Code om vad felet betyder. Be om en ledtråd, inte lösningen, och skriv koden själv. Fråga en kompis eller läraren.

## Testerna

| Problem | Lösning |
|---|---|
| Var ser du vad som är fel? | På GitHub: **Actions** → klicka på din senaste körning. Mer detaljer: **tester** → **Kör testerna**. |
| Ingen ny körning under Actions | Har du klickat **Push origin** i GitHub Desktop? |
| Fungerar på din dator men rött på GitHub | Har du sparat filen (Ctrl + S), gjort commit och push? Heter mappen och filen exakt som uppgiften, och ligger mappen i föreläsningsmappen, till exempel `prog1/lecture0/hello/hello.py`? |
| Hur läser jag ett rött test? | **testet skrev in** är det testet skrev när programmet frågade. **väntade sig** är det programmet skulle skriva ut. **så här blev det** visar hela körningen, precis som den hade sett ut i terminalen. |
| Allt ser rätt ut men testet är rött | Jämför noga **väntade sig** med **så här blev det**: stavning, stora/små bokstäver, mellanslag, skiljetecken. Läs tipset sist, om det finns. |
| En uppgift du inte är klar med är röd | Alla uppgifter i repot testas. Det är okej medan du jobbar. |

## GitHub Desktop

| Problem | Lösning |
|---|---|
| Dina ändringar syns inte i GitHub Desktop | Du har inte sparat filen, eller så ligger den utanför mappen `prog1`. |
| Du ser inte dina filer i VS Code | Öppna rätt mapp: i GitHub Desktop, **Repository → Open in Visual Studio Code**. |
| Fel gren | Uppgifterna gör du i `main`, projektet i `projectN`. Byt under **Current branch**. Ändringar du inte har committat kan Desktop flytta med eller spara undan. Välj det som verkar rimligt, eller fråga. |
| Ingen knapp **Create Pull Request** | Gå till ditt repo på GitHub → **Pull requests → New pull request**, välj din gren i rutan **compare**. |
| Du har fått en pull request **Uppdatering från läraren** | Merga den på GitHub. I GitHub Desktop: **Fetch** och **Pull** på `main`. Arbetar du i en projektgren: välj den och klicka **Branch → Update from main**, sedan **Push origin**. |
| En gren `origin/mall-…` syns i GitHub Desktop | Den kommer från lärarens uppdatering. Ignorera den. Den försvinner efter **Fetch origin** när läraren har städat bort den. |
| Fel i något du redan lämnat in | En uppgift: rätta i `main`, commit och push. Länken du lämnat in visar alltid din senaste version. Ett projekt: välj projektgrenen under **Current branch**, rätta, commit och push. Din pull request uppdateras av sig själv. |

## Terminalen, pytest och WSL

| Problem | Lösning |
|---|---|
| `No such file or directory` när du kör `python greet.py` | Du står i fel mapp. `cd lecture4/greet` först. Se var du står med `pwd`. |
| `No module named pytest` | Installera: `python -m pip install pytest`. |
| pytest hittar inga tester | Filen ska heta `test_något.py`, och funktionerna ska börja med `test_`. |
| `git pull` i WSL ber om lösenord | Kör `gh auth login` och sedan `gh auth setup-git`. Se [Projektet](../material/projekt.md#din-server-wsl). |
| Sidan på `localhost:8000` laddar inte | Körs `uvicorn` fortfarande i WSL-terminalen? Startade du med `--host 0.0.0.0`? |
| Ändringen syns inte på servern | Har du pushat från Windows och kört `git pull` i WSL? Startade du om `uvicorn`? |
