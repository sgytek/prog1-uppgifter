# Programmering 1: Python

**[Kom igång](#kom-igång)** · **[Så gör du en del](#så-gör-du-en-del)** · **[Del 1](#del-1-variabler-och-funktioner)** · **[Del 2](#del-2-villkor)** · **[Del 3](#del-3-loopar)** · **[Hjälp](info/hjalp.md)**

Spara den här sidan som bokmärke. Här finns allt du behöver i kursen.

---

## Kom igång

Görs en gång, före Del 1.

1. **Skapa ditt repo:** gå till [github.com/sgytek/prog1-mall](https://github.com/sgytek/prog1-mall) → **Use this template → Create a new repository**. Namn: `prog1`. Välj **Private**.
2. **Bjud in läraren:** i ditt repo, **Settings → Collaborators → Add people** → `mg-edu`.
3. **Hämta repot:** i GitHub Desktop, **File → Clone repository** → `prog1` → **Clone**.
4. **Öppna i VS Code:** i GitHub Desktop, **Repository → Open in Visual Studio Code**.

---

## Så gör du en del

Alla delar görs på samma sätt. Byt `N` mot delens nummer.

**1. Skapa en gren** i GitHub Desktop
- **Current branch** → `main` → **Fetch origin** (och **Pull origin** om den visas).
- **Current branch → New branch** → `delN` → **Create branch** → **Publish branch**.

**2. Titta på föreläsningen och koda med.** Pausa och skriv samma kod själv i VS Code. Spara övningskoden i mappen `forelasningN`.

**3. Gör uppgifterna.** Varje uppgift får en egen mapp med samma namn, till exempel `hej/hej.py`. Namnen måste stämma exakt, annars hittar testerna inte din kod. Kör programmet med ▶ i VS Code.

**4. Spara och testa**, varje gång något fungerar
- GitHub Desktop: skriv vad du gjort i **Summary** → **Commit to delN** → **Push origin**.
- **Repository → View on GitHub** → fliken **Actions**. Efter ungefär en minut: ✅ eller ❌.
- ❌? Klicka på körningen och läs vad som är fel. Rätta och gör om.

**5. Lämna in** när allt är ✅ (eller när du har kört fast)
- GitHub Desktop: **Create Pull Request**. Titel: `Del N` → **Create pull request**.
- **Reviewers** → `mg-edu`.
- Lämna in länken till din pull request i Classroom.

**6. Feedback.** Du får ett mejl när läraren har svarat.
- **Changes requested:** rätta i samma gren, commit och push igen.
- **Approved:** **Merge pull request → Confirm merge**. Klart!

---

## Del 1: Variabler och funktioner

Gren: `del1` · 🎬 [Föreläsning 0](https://cs50.harvard.edu/python/weeks/0/) · 📄 [Notes 0](https://cs50.harvard.edu/python/notes/0/)

### hej

Skriv `hej/hej.py` som frågar efter ett namn och hälsar.

```
Vad heter du? Ada
Hej, Ada!
```

Exakt format: `Hej, NAMN!` (kommatecken och utropstecken). Frågan får se ut hur du vill.

### summera

Skriv `summera/summera.py` som läser in två heltal (ett per rad) och skriver ut summan.

```
Första talet: 2
Andra talet: 3
5
```

Fundera: vad händer om du glömmer `int()`? Prova!

---

## Del 2: Villkor

Gren: `del2` · 🎬 [Föreläsning 1](https://cs50.harvard.edu/python/weeks/1/) · 📄 [Notes 1](https://cs50.harvard.edu/python/notes/1/)

### jamnt

Skriv `jamnt/jamnt.py` som läser in ett heltal och skriver ut `jämnt` eller `udda`.

```
Skriv ett tal: 7
udda
```

Tips: `%` ger resten vid division. Vad blir `12 % 2`? Och `7 % 2`? Fundera: är 0 jämnt?

### storst

Skriv `storst/storst.py` som läser in två heltal (ett per rad) och skriver ut det största. Är de lika ska programmet skriva `Lika`.

```
Första talet: 3
Andra talet: 8
8
```

Använd `if`, `elif` och `else`. Funktionen `max()` är inte tillåten den här gången!

### ja_nej

Skriv `ja_nej/ja_nej.py` som frågar `Gillar du Python?` och svarar:

| Svar | Utskrift |
|---|---|
| `ja` eller `j` | `Vad kul!` |
| `nej` eller `n` | `Synd!` |
| allt annat | `Svara ja eller nej` |

Stora/små bokstäver och mellanslag runt svaret ska inte spela roll: `JA` och `  ja  ` räknas också som ja.

Tips: `.lower()`, `.strip()` och `or`.

### betyg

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

Gren: `del3` · 🎬 [Föreläsning 2](https://cs50.harvard.edu/python/weeks/2/) · 📄 [Notes 2](https://cs50.harvard.edu/python/notes/2/)

### rovarsprak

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
