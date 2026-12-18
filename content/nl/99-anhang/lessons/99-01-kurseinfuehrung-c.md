---
title: Korte introductie C
chapter: 99-anhang
lesson: 99-01-kurseinfuehrung-c
order: 1
machine_translated: true
---
## Overzicht

Ondanks de inspanningen om de programmeertaal Rust geschikt te maken voor systeemprogrammering, is de oudere taal C nog steeds de belangrijkste programmeertaal voor systeemprogrammering. C heeft betrekkelijk weinig sleutelwoorden en een kleine taalomvang, maar is daardoor misschien juist zeer krachtig en veelzijdig. De syntaktische elegantie van modernere talen ontbreekt haar evenwel.

Een C-programma bestaat uit minimaal één .c-bestand plus eventuele headerbestanden, die middels een include-instructie worden opgenomen. De standaardbibliotheel levert functiedeclaraties en constanten in overeenkomstige headerbestanden.

Met

```c
#include <stdio.h>
```

kan bijvoorbeeld het headerbestand voor functies van de standaard-in-/uitvoer worden opgenomen. De include-instructies staan aan het begin van het .c-bestand.

Daarna volgen eventueel declaraties en definities van globale of externe variabelen, maar minimaal volgt de definitie van een main-functie, die als instappunt in het programma dient.

Een HelloWorld-programma:

```c
#include <stdio.h>

int main() {
    printf("Hello World\n");
    return 0;
}
```

## Gegevenstypen

C kent gegevenstypen voor gehele getallen en drijvende-kommagetallen, evenals voor tekens, en met een uitbreiding (C99) respectievelijk sinds C23 ook booleaanse waarden.

### Gehele getallen

In basis kent C het integer-type (kort `int`) voor gehele getallen.

Hoe lang een `int` is, hangt af van de gebruikte compiler respectievelijk de processorarchitectuur. `int` omvat minstens 16 bit, meestal 32 bit of soms zelfs 64 bit. De werkelijke lengte is vastgelegd in de constante `INT_MAX` (gedefinieerd in `limits.h`).

### Drijvende-kommagetallen

C kent drijvende-kommagetallen met eenvoudige (`float` met 32 bit) en dubbele precisie (`double` met 64 bit) volgens de IEEE-754-standard.

In de code kunnen de literalen voor beide typen worden gebruikt:

```c
float f = 3.14f;   // Einfache Genauigkeit
double d = 3.1415; // Doppelte Genauigkeit
```

### Tekens en tekenreeksen

Als tekentype wordt `char` gebruikt, dat meestal 8 bit groot is, soms ook 16 bit. De char-literalen worden tussen simple aanhalingstekens geplaatst.

Voorbeeld:

```c
	char c = 'A';
```

Een eigen string-gegevenstype voor tekens kent C helaas niet, er moet daarom een array van char worden gebruikt, waarvan in ieder geval een string als literaal kan worden gebruikt.

Voorbeeld:

```c
const char* str = "Hallo Welt";
```

### Booleaanse waarden

Lang had C geen booleaans type; men loste dit op door de numerieke waarde 0 (false) of 1 (true) toe te kennen. Dit kon men zelfs in vertakkingen gebruiken:

Voorbeeld:

```c
	int wahr = 1;
	if (wahr) { 
	//..
	}
```

Dit is echter foutgevoelig, zodat er met de C99-standard een headerbestand
`stdbool.h` werd geleverd, dat een gegevenstype `bool` met de twee mogelijke waarden `true` of `false` introduceert.

Sinds de C23-standard is dit headerbestand niet meer nodig, omdat het type `bool` nu vast is ingebouwd.

### Arrays

*[in uitvoering]*

### Gebruikersgedefinieerde typen

*[in uitvoering]*

## Instructies

*[in uitvoering]*

### Vertakking

*[in uitvoering]*

### Herhaling

*[in uitvoering]*

## Functies

*[in uitvoering]*