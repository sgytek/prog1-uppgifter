# Programmering 1: Python

**[Kom igång](#kom-igång)** · **[Så gör du en del](#så-gör-du-en-del)** · **[Del 1](#del-1-variabler-och-funktioner)** · **[Del 2](#del-2-villkor)** · **[Del 3](#del-3-loopar)** · **[Hjälp](info/hjalp.md)**

Spara den här sidan som bokmärke. Här finns allt du behöver i kursen.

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

**2. Titta på föreläsningen och koda med.** Länken finns under varje del nedan.
- **Pausa videon** varje gång föreläsaren skriver kod.
- **Skriv samma kod själv** i VS Code, i en mapp för föreläsningen (namnet står under varje del, t.ex. `forelasning0`). Skriv koden, kopiera den inte.
- **Kör koden** och se att den fungerar. Gör den inte det? Leta efter skillnaden.
- **Ändra något** och kör igen. Vad händer?

Du lär dig programmera med händerna, inte genom att titta på någon annan. Anteckningarna (Notes) har all kod i text, bra för att repetera.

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

**5. Lämna in** när allt är ✅ (eller när du har kört fast)
- GitHub Desktop: **Create Pull Request**. Titel: `Del N` → **Create pull request**.
  - En *pull request* är en begäran om att föra in din grens ändringar i `main`. Där kan läraren läsa koden, kommentera enskilda rader och godkänna. Programmerare granskar varandras kod på samma sätt i arbetslivet.
- **Reviewers** → `mg-edu`.
- Lämna in länken till din pull request i Classroom.

**6. Feedback.** Du får ett mejl när läraren har svarat.
- **Changes requested:** rätta i samma gren, commit och push igen.
- **Approved:** **Merge pull request → Confirm merge**. Klart! *Merge* för in grenens ändringar i `main`.

---

## Del 1: Variabler och funktioner

Gren: `del1`

### 🎬 [Föreläsning 0: Functions, Variables](https://cs50.harvard.edu/python/weeks/0/)

### 📄 [Anteckningar till föreläsning 0](https://cs50.harvard.edu/python/notes/0/)

> [!IMPORTANT]
> **Koda med!** Pausa varje gång föreläsaren skriver kod. Skriv samma kod själv i mappen `forelasning0`, kör den och se att den fungerar.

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

---

## Del 2: Villkor

Gren: `del2`

### 🎬 [Föreläsning 1: Conditionals](https://cs50.harvard.edu/python/weeks/1/)

### 📄 [Anteckningar till föreläsning 1](https://cs50.harvard.edu/python/notes/1/)

> [!IMPORTANT]
> **Koda med!** Pausa varje gång föreläsaren skriver kod. Skriv samma kod själv i mappen `forelasning1`, kör den och se att den fungerar.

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

---

## Del 3: Loopar

Gren: `del3`

### 🎬 [Föreläsning 2: Loops](https://cs50.harvard.edu/python/weeks/2/)

### 📄 [Anteckningar till föreläsning 2](https://cs50.harvard.edu/python/notes/2/)

> [!IMPORTANT]
> **Koda med!** Pausa varje gång föreläsaren skriver kod. Skriv samma kod själv i mappen `forelasning2`, kör den och se att den fungerar.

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

---

[Hjälp och vanliga problem](info/hjalp.md) · [För lärare](info/larare.md)

Föreläsningar och Notes: [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/) (Harvard University), [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Uppgifterna är egna.
