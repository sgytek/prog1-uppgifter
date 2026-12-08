# Datorn och Python

[← Startsidan](../README.md)

Vad händer egentligen när du trycker ▶ i VS Code?

## Källkod och tolk

Det du skriver i `hello.py` är **källkod**: text som människor kan läsa. Datorns processor förstår inte text. Den förstår bara **maskinkod**, långa rader med ettor och nollor.

Någon måste översätta. Det finns två sätt:

| | Hur | Exempel |
|---|---|---|
| **Kompilator** | Översätter hela programmet till maskinkod *innan* det körs. Du får en färdig programfil. | C, C++, Rust, Go |
| **Tolk** (interpreter) | Läser programmet och kör det direkt, steg för steg. | Python, JavaScript |

Python använder en **tolk**. När du trycker ▶ kör VS Code egentligen ett kommando i terminalen:

```
python hello.py
```

`python` är tolken, ett program som någon annan har skrivit (i C!). Den läser `hello.py` och gör det som står där, rad för rad. Det är därför ett fel på rad 10 inte märks förrän programmet kommer dit.

## Exekveringsmiljö

Ditt program körs aldrig ensamt. Det körs i en **exekveringsmiljö**, alltså allt runt omkring som behövs för att det ska fungera:

```
┌──────────────────────────────┐
│  ditt program (hello.py)      │
├──────────────────────────────┤
│  Python-tolken + bibliotek   │
├──────────────────────────────┤
│  operativsystem              │  Windows, Linux, macOS
├──────────────────────────────┤
│  hårdvara                    │  processor, minne, disk
└──────────────────────────────┘
```

- **Operativsystemet** (OS) delar ut processorns tid, minnet och filerna mellan alla program som körs.
- **Hårdvaran** gör själva jobbet. Processorn räknar, minnet (RAM) håller det programmet arbetar med just nu, och disken sparar filer.

Ditt program frågar tolken, tolken frågar operativsystemet, och operativsystemet styr hårdvaran. När du skriver `print("Hello")` hamnar texten till slut som pixlar på skärmen via alla lagren.

**Samma program, olika miljöer.** När du pushar körs dina tester på en Linux-dator hos GitHub, inte på din dator. Det är en annan exekveringsmiljö. Därför kan något fungera hos dig men inte där, till exempel om filen heter `Hello.py` (Windows bryr sig inte om stora bokstäver, Linux gör det).

```python
import platform
import sys

print("Operating system:", platform.system())
print("Python version:", sys.version)
print("Processor:", platform.machine())
```

Kör programmet på din dator. Kör det sedan i WSL (se [Terminalen och Linux](terminal-och-linux.md)). Vad skiljer?

## Minne och variabler

En variabel är ett namn på en plats i minnet. När programmet slutar försvinner allt i minnet. Vill du spara något till nästa gång måste det skrivas till en **fil** på disken (föreläsning 6).

## Ettor och nollor

All data i datorn lagras som **bitar**, ettor och nollor. Åtta bitar är en **byte**.

```python
print(bin(5))       # 0b101: the number 5 in binary
print(ord("A"))     # 65: the letter A is stored as the number 65
print(chr(229))     # å
```

Text, bilder och ljud är alla bara tal som programmen har kommit överens om hur de ska tolka.

## Möjligheter och begränsningar

Datorer är extremt snabba och gör exakt vad de blir tillsagda, varje gång. Det är också begränsningen: de gör *exakt* det du skrev, inte det du menade.

- **Decimaltal blir inte alltid exakta**, eftersom de lagras binärt. Se [Datatyper](datatyper.md).
- **Minnet och tiden är ändliga.** Ett program som ska gå igenom alla möjliga lösenord kan ta längre tid än universums ålder.
- **Datorn förstår ingenting.** Den följer instruktioner. Även en AI är ett program som räknar fram sannolika svar, och den kan ha fel med full säkerhet.
