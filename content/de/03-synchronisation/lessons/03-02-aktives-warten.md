---
title: Aktives Warten
chapter: 03-synchronisation
lesson: 03-02-aktives-warten
order: 2
---
Aktives Warten, auch als „Busy Waiting" bezeichnet, ist eine Synchronisationstechnik, bei der ein Prozess kontinuierlich den Zustand einer Bedingung überprüft, bis diese erfüllt ist. Während des aktiven Wartens verbraucht der Prozess CPU-Zeit, ohne produktive Arbeit zu verrichten. Diese Methode wird typischerweise in Situationen eingesetzt, in denen erwartet wird, dass die Wartezeit sehr kurz ist oder wenn keine anderen Synchronisationsmechanismen zur Verfügung stehen.

Das Grundprinzip des aktiven Wartens lässt sich durch eine einfache Schleife veranschaulichen:

```
while (!condition) {
    // Kontinuierliches Überprüfen der Bedingung
}
// Bedingung ist erfüllt, Fortfahren mit der Ausführung
// Verhindern, dass andere Prozesse die while-Schleife verlassen
condition = false;

.. // Anweisungen im kritischen Abschnitt

// Kritischen Abschnitt verlassen
condition = true;
```

Problematisch am oben stehenden Code ist, dass die Prüfung der Bedingung in der While-Schleife und das Betreten des kritischen Abschnitts durch Setzen der Variable `condition` nicht atomar sind. Wir können uns nicht sicher sein, dass nicht zwischen den beiden Anweisungen ein Taskwechsel stattfindet oder ein zweiter Prozess nicht ebenfalls in diesem Moment die gleichen Anweisungen ausführt.
Entweder benötigen wir dafür Unterstützung der Hardware (siehe Abschnitt Hardwareunterstützung: Test-and-Set-Befehl) oder wir müssen eine intelligentere Software-Lösung (siehe Abschnitt Softwarelösungen für aktives Warten) dafür finden.

Obwohl aktives Warten in bestimmten Szenarien nützlich sein kann, ist es oft ineffizient, da es aktiv CPU-Ressourcen verwendet. In Linux wird aktives Warten im Kern an wenigen Stellen eingesetzt, wenn eine fortgeschrittenere Synchronisationstechnik zu viel Overhead verursachen würde, bspw. wenn der Kernel nur wenige CPU-Takte auf die Änderung der Bedingung warten muss.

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

Zur Erklärung:

- Interesse anzeigen:
Wenn Prozess Pi den kritischen Abschnitt betreten möchte, setzt er `interested[i]` auf `true`.

- Turn setzen:
Pi setzt turn auf den Index des anderen Prozesses $(1 - i)$. Dies signalisiert, dass der andere Prozess den nächsten Zug machen kann, wenn er bereit ist.

- Aktives Warten:
Pi geht in eine Schleife, in der er prüft, ob turn immer noch auf $i$ zeigt (was bedeuten würde, dass er dran ist) und ob der andere Prozess immer noch interessiert ist (`interested[1 - i]`).
Solange turn nicht i ist und der andere Prozess interessiert ist, wartet Pi aktiv in der Schleife.

- Kritischer Abschnitt:
Sobald turn auf i gesetzt wird und der andere Prozess nicht mehr interessiert ist, kann Pi den kritischen Abschnitt betreten.

- Verlassen des kritischen Abschnitts:
Nachdem Pi den kritischen Abschnitt verlassen hat, setzt er `interested[i]` auf `false`, um anzuzeigen, dass er kein Interesse mehr daran hat, den kritischen Abschnitt zu betreten.

Ein Beispiel: Angenommen, P0 und P1 möchten den kritischen Abschnitt betreten:

- P0 ruft `enter_critical_section(0)`:
`interested[0] = true`
`turn = 1` (setzt turn auf P1)

- P1 ruft `enter_critical_section(1)`:
`interested[1] = true`
`turn = 0` (setzt turn auf P0)

- P0 überprüft in der Schleife: `turn != 0` und `interested[1] == true`. Da P1 den Ball (`turn` ist 1) wieder P0 zugespielt hat, verlässt P0 die Schleife und die Methode kehrt zurück. P0 betritt nun den kritischen Abschnitt.

- P1 überprüft in der Schleife: `turn != 1` und `interested[0] == true`. Da beide Bedingungen wahr sind, wartet P1 aktiv.

- Angenommen, P0 verlässt den kritischen Abschnitt:
`interested[0] = false`

- P1 überprüft in der Schleife: `turn != 1` und `interested[0] == false`. Da `interested[0]` jetzt `false` ist, kann P1 den kritischen Abschnitt betreten.

Der Algorithmus ist durch die häufige weil aktive Prüfung der Bedingungen nicht
Ressourcen-effizient, aber auf Systemen ohne Hardware-Unterstützung für Aktives Warten durchaus nützlich (wobei man sich fragen muss, welche Systeme, die Multiprozessing in der Hardware unterstützen keinen Support für Aktives Warten besitzen).

### Hardwareunterstützung: Test-and-Set-Befehl

Um die Effizienz des aktiven Wartens zu verbessern und atomare Operationen zu ermöglichen, bieten moderne Prozessoren spezielle Hardwarebefehle wie den „Test-and-Set"-Befehl. Dieser Befehl ermöglicht es, eine Variable in einem einzigen, nicht unterbrechbaren Schritt zu überprüfen und zu setzen.

Der „Test-and-Set"-Befehl kann wie folgt in Pseudocode dargestellt werden (also die Hardware implementiert dies ungefähr so):

```
boolean TestAndSet(int* i) {
    if (*i == 0) {
        *i = 1;
        return true;
    } else {
        return false;
    }
}
```

Mit Hilfe dieses Befehls kann ein einfacher Sperrmechanismus implementiert werden:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

Diese Implementierung gewährleistet, dass nur ein Prozess zur Zeit den kritischen Abschnitt betreten kann.