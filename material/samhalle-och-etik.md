# Programmering och samhället

[← Startsidan](../README.md)

Program styr allt mer: vem som får lån, vilka filmer du rekommenderas, hur sjukvården prioriterar och vilka nyheter du ser. Den som programmerar fattar beslut som påverkar andra.

## Vem bygger tekniken, och för vem?

Programmerare bygger ofta för människor som liknar dem själva. Det får följder:

- **Ansiktsigenkänning** har visat sig fungera sämre på personer med mörk hy, eftersom systemen tränades mest på bilder av ljushyade.
- **Taligenkänning** har haft svårare att förstå dialekter och brytning.
- **Formulär** som kräver ett förnamn och ett efternamn, eller bara två kön, fungerar inte för alla.
- **Appar** som kräver den nyaste mobilen, snabbt internet eller ett bankkonto stänger ute dem som inte har det.

Programmeringsbranschen domineras fortfarande av män, och av personer med liknande bakgrund. Ju fler olika perspektiv som finns med när något byggs, desto fler upptäcker problemen i tid.

**Diskutera:** Vem är användaren av ditt projekt? Vem kan ha svårt att använda det?

## Tillgänglighet

Ungefär var sjätte människa i världen har en funktionsnedsättning, enligt WHO. Ett program som bara går att använda med mus, eller har grå text på grå bakgrund, utesluter många. Se [Tillgänglighet](webb-och-api.md#tillgänglighet).

## Etik

- **Data och integritet:** vad samlar programmet in om användaren, och behövs det verkligen? I EU styr **GDPR** hur personuppgifter får hanteras.
- **Ansvar:** om ett program gör fel, vems är felet? Programmerarens, företagets eller användarens?
- **AI:** vem bär ansvaret för kod som en AI har skrivit? (Du, om du har pushat den.)
- **Automatiserade beslut:** ska ett program få bestämma vem som får jobbet, utan att en människa tittar?

## Upphovsrätt och licenser

Kod och material skyddas av upphovsrätt. En **licens** säger vad andra får göra med det.

- Kursens föreläsningar kommer från CS50 och har licensen **CC BY-NC-SA**: du får använda och ändra dem, om du anger källan (BY), inte tjänar pengar på dem (NC) och delar vidare med samma licens (SA).
- **Öppen källkod** (open source), till exempel Python och Linux, får alla läsa, använda och förbättra. Stora delar av internet bygger på det.
- **AI och upphovsrätt** är en öppen fråga: AI-modeller har tränats på andras kod och texter, ofta utan att någon frågat.

## Programspråk: traditioner och trender

Det finns hundratals programspråk. Samma program i tre av dem:

**Python** (tolkat, enkel syntax, används till allt från AI till webb):

```python
name = input("What's your name? ")
print(f"Hello, {name}!")
```

**JavaScript** (körs i alla webbläsare, och på servrar med Node.js):

```javascript
const name = prompt("What's your name?");
console.log(`Hello, ${name}!`);
```

**C** (kompilerat, från 1972, snabbt och nära hårdvaran, används i operativsystem):

```c
#include <stdio.h>

int main(void)
{
    char name[50];
    printf("What's your name? ");
    scanf("%49s", name);
    printf("Hello, %s!\n", name);
}
```

Lägg märke till hur mycket mer man måste tänka på i C: hur mycket minne namnet får ta, och exakt vilken typ varje värde har.

**Trender just nu:**

- **AI-stödd utveckling:** AI som GitHub Copilot skriver kod efter instruktioner. Programmerarens roll flyttas mot att bestämma vad som ska byggas, och att läsa, granska och testa koden.
- **Säkrare språk:** Rust ersätter C på allt fler ställen, eftersom det förhindrar många minnesfel.
- **Automatisering, devops:** test och driftsättning sker automatiskt vid varje push, som i den här kursen.
