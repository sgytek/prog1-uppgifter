# Terminalen och Linux

[← Startsidan](../README.md)

## Terminalen

I **terminalen** styr du datorn med textkommandon i stället för att klicka. Det låter gammaldags, men nästan all programmering och alla servrar sköts så. Det går snabbare, och kommandon kan sparas och upprepas.

| Kommando | Gör | Exempel |
|---|---|---|
| `pwd` | visar vilken mapp du står i | `pwd` |
| `ls` | listar filerna i mappen | `ls` |
| `cd` | byter mapp | `cd prog1`, `cd ..` (upp en nivå), `cd ~` (hem) |
| `mkdir` | skapar en mapp | `mkdir lecture0` |
| `python3` | kör ett Python-program | `python3 hello.py` |
| `code` | öppnar en fil i VS Code | `code hello.py` |
| **Ctrl + C** | avbryter programmet som körs | |
| **↑** | visar förra kommandot | |
| **Tab** | fyller i fil- och mappnamn | |

## Sökvägar

En **sökväg** (path) säger var en fil ligger.

- Windows: `C:\Users\ada\prog1\lecture0\hello\hello.py`
- Linux: `/home/ada/prog1/lecture0/hello/hello.py`

Linux har inga enhetsbokstäver som `C:`. Allt börjar i `/`, och din hemmapp är `~`. Linux skiljer också på stora och små bokstäver: `Hello.py` och `hello.py` är två olika filer.

## WSL: Linux i Windows

**WSL** (Windows Subsystem for Linux) kör ett riktigt Linux (Ubuntu) inuti Windows. Nästan alla servrar på internet kör Linux, så i kursen använder vi WSL som vår **server**.

Starta WSL: Start-menyn → **Ubuntu** (eller skriv `wsl` i en vanlig terminal).

Windows-filerna finns i WSL under `/mnt/c/`. Din Windows-hemmapp är alltså ungefär `/mnt/c/Users/DITTNAMN/`.

## Paket och pakethanterare

Program installeras i Linux med en **pakethanterare**:

```bash
sudo apt update
sudo apt install python3-venv python3-pip
```

`sudo` betyder "kör som administratör". Linux frågar efter ditt WSL-lösenord.

Python har en egen pakethanterare, **pip**, för Python-bibliotek:

```bash
pip install requests
```

**På din Windows-dator** skriver du i stället `py -m pip install requests` i terminalen i VS Code. `-m` betyder "kör modulen": `py` startar Python, som kör sin egen `pip`. Då hamnar biblioteket i samma Python som kör dina program. Ett fristående `pip`-kommando kan höra till en annan Python, eller saknas.

## Hitta paket

Det finns hundratusentals Python-paket på **[PyPI](https://pypi.org)** (*Python Package Index*), där pip hämtar dem.

1. **Sök** på [pypi.org](https://pypi.org), till exempel på `ascii art` eller `colors`. Eller fråga Copilot vilka paket som passar det du vill göra.
2. **Läs paketets sida:** vad det gör, exempel på hur det används, och länken till dokumentationen.
3. **Kolla att det går att lita på:** uppdateras det (datum för senaste version)? Används det av många (länken till GitHub, antal stjärnor)? Ett paket kör kod på din dator, så installera bara sådant du litar på. Stava rätt: det finns falska paket med nästan samma namn som kända paket.
4. **Installera** i terminalen i VS Code: `py -m pip install pyfiglet`
5. **Prova** i `scratch.py` med exemplen från paketets sida.

Några som är roliga att börja med: `pyfiglet` (stora rubriker), `rich` (färger och tabeller), `cowsay`, `emoji`.

| Kommando (Windows) | Gör |
|---|---|
| `py -m pip install paket` | installerar |
| `py -m pip show paket` | visar version och om det är installerat |
| `py -m pip list` | listar alla installerade paket |
| `py -m pip uninstall paket` | avinstallerar |

## Virtuell miljö

Olika projekt behöver olika bibliotek och versioner. En **virtuell miljö** (venv) är en egen mapp med bibliotek för ett enda projekt, så att projekten inte krockar. I kursen använder du en venv på **servern i WSL**, där ditt projekt körs. På din Windows-dator behövs ingen.

```bash
cd ~/server/prog1/project
python3 -m venv .venv            # create the environment (once)
source .venv/bin/activate        # activate it (every time you open the terminal)
pip install fastapi uvicorn      # installed only in this environment
```

När miljön är aktiv står `(.venv)` först på raden. Skriv `deactivate` för att lämna den.

Lista bibliotek i en fil, `requirements.txt`, så kan vem som helst installera samma sak med `pip install -r requirements.txt`. I projektet ligger den i `project/requirements.txt`. Mappen `.venv` ska inte committas, och den finns redan i `.gitignore` i ditt repo.

## Processer

Ett program som körs är en **process**. Operativsystemet håller reda på alla processer och delar ut processortid mellan dem.

```bash
ps aux        # list all processes
top           # live list, quit with q
```

En server är bara en process som körs hela tiden och väntar på förfrågningar. Se [Webben och API:er](webb-och-api.md).
