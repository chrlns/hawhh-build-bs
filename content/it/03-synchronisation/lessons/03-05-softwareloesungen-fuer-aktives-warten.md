---
title: Soluzioni software per l'attesa attiva
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
machine_translated: true
---
### Soluzioni software per l'attesa attiva

Esistono diverse soluzioni software per l'implementazione dell'attesa attiva, che cercano di soddisfare i requisiti fondamentali della mutua esclusione. Una soluzione nota è l'algoritmo di Peterson, presentato nel 1981 da Gary L. Peterson. Questo algoritmo garantisce la mutua esclusione per due processi, senza necessità di supporto hardware.

L'algoritmo di Peterson utilizza due variabili condivise:

- `turn`: una variabile che indica quale processo può entrare nel prossimo turno nella sezione critica.
- `interested`: un array di booleani che indica se un processo è interessato a entrare nella sezione critica. Con due processi P0 e P1, `interested[0]` rappresenta P0 e `interested[1]` rappresenta P1. La variabile è talvolta chiamata anche `flag`.

Ecco lo pseudocodice dell'algoritmo di Peterson per due processi:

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

Per la spiegazione in breve (`interested` è talvolta chiamata anche `flag`): il processo Pi dichiara prima il proprio interesse (`interested[i] = true`) e poi cede la priorità all'altro processo (`turn = 1 - i`). Finché `turn != i` **e** l'altro processo è interessato, Pi rimane nel ciclo (attesa attiva). Appena una delle condizioni non è più soddisfatta, Pi entra nella sezione critica; uscendo, riporta `interested[i]` a `false`.

Un esempio con P0 e P1:

1. P0 chiama `enter_critical_section(0)`: `interested[0] = true`, `turn = 1`.
2. P1 chiama `enter_critical_section(1)`: `interested[1] = true`, `turn = 0`.
3. P0 verifica: `turn` è ora 0 (P1 ha impostato turn su P0), quindi la condizione del ciclo `turn != 0` non è soddisfatta — P0 esce dal ciclo ed entra nella sezione critica. P1 verifica: `turn != 1` e `interested[0]` sono entrambi veri, P1 attende attivamente.
4. P0 esce dalla sezione: `interested[0] = false`. Così anche la condizione di attesa di P1 è soddisfatta — P1 entra nella sezione critica.

A causa del controllo frequente e attivo delle condizioni, l'algoritmo non è efficiente dal punto di vista delle risorse; tuttavia, su sistemi privi di supporto hardware per la sincronizzazione, può essere comunque utile.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::