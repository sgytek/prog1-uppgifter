# ja_nej

[← Del 2](../delar/del2.md)

Skriv `ja_nej.py` som frågar `Gillar du Python?` och svarar så här:

| Svar | Utskrift |
|---|---|
| `ja` eller `j` | `Vad kul!` |
| `nej` eller `n` | `Synd!` |
| allt annat | `Svara ja eller nej` |

Programmet ska inte bry sig om stora/små bokstäver eller mellanslag före och efter svaret: `JA`, `Ja` och `  ja  ` räknas också som ja.

```
$ python ja_nej.py
Gillar du Python? Ja
Vad kul!
```

```
$ python ja_nej.py
Gillar du Python? kanske
Svara ja eller nej
```

Tips: kolla in `.lower()`, `.strip()` och `or`.

Fundera: vad ska `jaha` ge?

## Kom igång

Står du i grenen `del2`? Se [Del 2](../delar/del2.md), steg 1. Skapa sedan uppgiftens mapp och fil i terminalen i VS Code:

```
cd ~/prog1
mkdir ja_nej
cd ja_nej
code ja_nej.py
```

Mappen och filen måste heta exakt så, annars hittar testerna dem inte.

Kör ditt program och prova själv, med flera olika inmatningar:

```
python ja_nej.py
```

(Mac: `python3` i stället för `python`.)

Spara en commit när något fungerar, och gärna ofta:

```
git add -A
git commit -m "ja_nej: beskriv vad du har gjort"
```

## Testa på GitHub

När du tycker att uppgiften är klar, pusha:

```
git push -u origin del2
```

Gå till ditt repo på GitHub och klicka på fliken **Actions**. Efter ungefär en minut får din push en grön bock ✓ eller ett rött kryss ✗. Klicka på den för att se resultatet för `ja_nej`.

**Rött?** Läs vad testet väntade sig och vad ditt program skrev ut. Rätta, kör programmet själv igen, och gör `git add`, `git commit` och `git push` igen. Uppgiften är klar när `ja_nej` är grön.

Gå sedan tillbaka till [Del 2](../delar/del2.md) och ta nästa uppgift. Har du kört fast? Se [Hjälp](../hjalp.md).
