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

## Gör så här

1. I VS Code: skapa mappen `ja_nej` i `prog1`, och filen `ja_nej.py` i den mappen. Namnen måste stämma exakt.
2. Kör programmet med ▶ uppe till höger och prova själv.
3. Spara och testa: commit och push i GitHub Desktop, se [Del 2, steg 3](../delar/del2.md#3-gör-uppgifterna).

Klar när `ja_nej` är grön under **Actions**. [← Tillbaka till Del 2](../delar/del2.md)
