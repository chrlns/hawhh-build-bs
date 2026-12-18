---
title: Softwareoplossingen voor drukwachten
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
machine_translated: true
---
### Softwareoplossingen voor drukwachten

Er bestaan verschillende softwareoplossingen voor de implementatie van drukwachten, die proberen te voldoen aan de basisvereisten ten aanzien van wederzijdse uitsluiting. Een bekende oplossing is het Peterson-algoritme, dat in 1981 door Gary L. Peterson werd gepresenteerd. Dit algoritme garandeert wederzijdse uitsluiting voor twee processen zonder dat er hardware-ondersteuning nodig is.

Het Peterson-algoritme gebruikt twee gedeelde variabelen:

- `turn`: een variabele die aangeeft welk proces als volgende de kritieke sectie mag betreden.
- `interested`: een array van booleans die aangeeft of een proces geïnteresseerd is in het betreden van de kritieke sectie. Bij twee processen P0 en P1 vertegenwoordigt `interested[0]` P0 en `interested[1]` P1. De variabele wordt soms ook aangeduid als `flag`.

Hier is de pseudocode voor het Peterson-algoritme voor twee processen:

```
// Variablen für einen kritischen Abschnitt
int turn;  // Initialisiert mit 0 oder 1
boolean interested[2];  // Beide auf false initialisiert

// Prozedur für Prozess Pi (i = 0 oder 1)
void enter_critical_section(int i) {
	int other = 1 - i;     // Index des anderen Prozesses
	interested[i] = true;  // Zeige Interesse am Betreten des kritischen Abschnitts
	turn = other;  // Setze turn auf den anderen Prozess
	while (turn != i && interested[other]) {  // Aktives Warten
		// Warte, bis entweder turn auf i gesetzt wird oder 
		// der andere Prozess nicht mehr interessiert ist
	}
}

void leave_critical_section(int i) {
	interested[i] = false;  // Zeige kein Interesse mehr
}
```

Ter toelichting in het kort (`interested` wordt soms ook aangeduid als `flag`): proces Pi meldt eerst interesse (`interested[i] = true`) en geeft dan de andere proces de voorrang (`turn = 1 - i`). Zolang `turn != i` **en** de andere proces geïnteresseerd is, blijft Pi in de lus (drukwaiten). Zodra aan een van de voorwaarden niet meer wordt voldaan, betreedt Pi de kritieke sectie; bij het verlaten zet hij `interested[i]` weer op `false`.

Een voorbeeld met P0 en P1:

1. P0 roept `enter_critical_section(0)` aan: `interested[0] = true`, `turn = 1`.
2. P1 roept `enter_critical_section(1)` aan: `interested[1] = true`, `turn = 0`.
3. P0 controleert: `turn` is nu 0 (P1 heeft turn op P0 gezet), dus de lusvoorwaarde `turn != 0` is niet vervuld — P0 verlaat de lus en betreedt de kritieke sectie. P1 controleert: `turn != 1` en `interested[0]` zijn beide waar, P1 wacht actief.
4. P0 verlaat de sectie: `interested[0] = false`. Met dat is de wachtpoging van P1 voorbij — P1 betreedt de kritieke sectie.

Door het frequente actieve controleren van de voorwaarden is het algoritme niet resource-efficiënt; op systemen zonder hardware-ondersteuning voor synchronisatie kan het echter best nuttig zijn.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::