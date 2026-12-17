---
title: Softwarelösungen für aktives Warten
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
---
### Softwarelösungen für aktives Warten

Es gibt verschiedene Softwarelösungen für die Implementierung von aktivem Warten, die versuchen, die grundlegenden Anforderungen an den wechselseitigen Ausschluss zu erfüllen. Eine bekannte Lösung ist der Peterson-Algorithmus, der 1981 von Gary L. Peterson vorgestellt wurde. Dieser Algorithmus gewährleistet den wechselseitigen Ausschluss für zwei Prozesse, ohne Hardware-Unterstützung zu benötigen.

Der Peterson-Algorithmus verwendet zwei gemeinsam genutzte Variablen:

- `turn`: Eine Variable, die angibt, welcher Prozess als nächstes den kritischen Abschnitt betreten darf.
- `interested`: Ein Array von Booleans, das anzeigt, ob ein Prozess daran interessiert ist, den kritischen Abschnitt zu betreten. Bei zwei Prozessen P0 und P1 repräsentiert `interested[0]` P0 und `interested[1]` P1. Die Variable wird manchmal auch als `flag` bezeichnet.

Hier ist der Pseudocode für den Peterson-Algorithmus für zwei Prozesse:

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

Zur Erklärung in Kurzform (`interested` wird manchmal auch als `flag` bezeichnet): Prozess Pi meldet zuerst Interesse (`interested[i] = true`) und räumt dann dem anderen Prozess den Vorrang ein (`turn = 1 - i`). Solange `turn != i` **und** der andere Prozess interessiert ist, verharrt Pi in der Schleife (aktives Warten). Sobald eine der Bedingungen entfällt, betritt Pi den kritischen Abschnitt; beim Verlassen setzt er `interested[i]` wieder auf `false`.

Ein Beispiel mit P0 und P1:

1. P0 ruft `enter_critical_section(0)` auf: `interested[0] = true`, `turn = 1`.
2. P1 ruft `enter_critical_section(1)` auf: `interested[1] = true`, `turn = 0`.
3. P0 prüft: `turn` ist jetzt 0 (P1 hat turn auf P0 gesetzt), die Schleifenbedingung `turn != 0` ist also unerfüllt — P0 verlässt die Schleife und betritt den kritischen Abschnitt. P1 prüft: `turn != 1` und `interested[0]` sind beide wahr, P1 wartet aktiv.
4. P0 verlässt den Abschnitt: `interested[0] = false`. Damit ist auch P1s Wartedingung erledigt — P1 betritt den kritischen Abschnitt.

Durch das häufige aktive Prüfen der Bedingungen ist der Algorithmus nicht ressourceneffizient; auf Systemen ohne Hardware-Unterstützung für Synchronisation kann er jedoch durchaus nützlich sein.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::
