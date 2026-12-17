---
title: Software Solutions for Busy Waiting
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
machine_translated: true
---
### Software Solutions for Busy Waiting

There are various software solutions for implementing busy waiting that try to meet the basic requirements for mutual exclusion. One well-known solution is Peterson's algorithm, which was presented by Gary L. Peterson in 1981. This algorithm guarantees mutual exclusion for two processes without requiring hardware support.

Peterson's algorithm uses two shared variables:

- `turn`: A variable that indicates which process may enter the critical section next.
- `interested`: An array of booleans that indicates whether a process is interested in entering the critical section. With two processes P0 and P1, `interested[0]` represents P0 and `interested[1]` represents P1. The variable is sometimes also referred to as `flag`.

Here is the pseudocode for Peterson's algorithm for two processes:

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

Brief explanation (`interested` is sometimes also referred to as `flag`): Process Pi first declares its interest (`interested[i] = true`) and then gives the other process precedence (`turn = 1 - i`). As long as `turn != i` **and** the other process is interested, Pi stays in the loop (busy waiting). As soon as one of the conditions no longer holds, Pi enters the critical section; when leaving, it sets `interested[i]` back to `false`.

An example with P0 and P1:

1. P0 calls `enter_critical_section(0)`: `interested[0] = true`, `turn = 1`.
2. P1 calls `enter_critical_section(1)`: `interested[1] = true`, `turn = 0`.
3. P0 checks: `turn` is now 0 (P1 has set turn to P0), so the loop condition `turn != 0` is not fulfilled — P0 leaves the loop and enters the critical section. P1 checks: `turn != 1` and `interested[0]` are both true, P1 waits actively.
4. P0 leaves the section: `interested[0] = false`. This also resolves P1's waiting condition — P1 enters the critical section.

Due to the frequent active checking of the conditions, the algorithm is not resource-efficient; however, on systems without hardware support for synchronization it can still be quite useful.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::