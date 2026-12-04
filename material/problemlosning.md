# Problemlösning: algoritmer, pseudokod och flödesscheman

[← Startsidan](../README.md)

## Algoritm

En **algoritm** är en exakt beskrivning, steg för steg, av hur man löser ett problem. Ett recept är en algoritm. Ett program är en algoritm skriven så att en dator kan följa den.

Bra programmerare tänker ut algoritmen *innan* de skriver kod.

## Pseudokod

**Pseudokod** är en algoritm skriven med vanliga ord, nästan som kod men utan att bry sig om exakt syntax. Exempel för uppgiften `largest`:

```
läs in tal a
läs in tal b
om a är större än b
    skriv a
annars om b är större än a
    skriv b
annars
    skriv "Lika"
```

Nu är det lätt att skriva Python:

```python
a = int(input("Första talet: "))
b = int(input("Andra talet: "))
if a > b:
    print(a)
elif b > a:
    print(b)
else:
    print("Lika")
```

**Tips:** skriv pseudokoden som kommentarer i filen först, och fyll sedan i koden under varje kommentar.

## Flödesschema

Ett **flödesschema** visar samma sak som en bild. Rutor är steg, romber är frågor med ja/nej.

```mermaid
flowchart TD
    A([Start]) --> B[/Läs in a och b/]
    B --> C{a > b?}
    C -- ja --> D[/Skriv a/]
    C -- nej --> E{b > a?}
    E -- ja --> F[/Skriv b/]
    E -- nej --> G[/Skriv Lika/]
    D --> H([Slut])
    F --> H
    G --> H
```

| Form | Betyder |
|---|---|
| Rundad ruta | start eller slut |
| Parallellogram | inmatning eller utskrift |
| Rektangel | ett steg, en beräkning |
| Romb | en fråga, ett val |

Flödesscheman kan ritas på papper, i [draw.io](https://app.diagrams.net) eller som text med Mermaid, som ovan. GitHub ritar Mermaid automatiskt i `.md`-filer.

## Bryt ner problemet

Stora problem löses genom att delas upp i mindre:

1. **Förstå problemet.** Vad är indata? Vad ska komma ut? Testa själv med papper och penna.
2. **Dela upp** i små steg som var och ett är lätt.
3. **Lös ett steg i taget,** och testkör efter varje steg.
4. **Testa gränsfallen:** 0, negativa tal, tom text, exakt på gränsen.
