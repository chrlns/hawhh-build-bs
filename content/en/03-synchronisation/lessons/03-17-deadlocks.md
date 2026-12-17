---
title: Deadlocks
chapter: 03-synchronisation
lesson: 03-17-deadlocks
order: 17
machine_translated: true
---
A deadlock is a state in a system with multiple processes in which a set of processes (at least two) is blocked and each process is waiting for an event that can only be triggered by another process from this set. This state leads to a standstill of the system, since none of the involved processes can make progress.

A classic example of a deadlock is the already mentioned "dining philosophers problem".

Another example is the "resource deadlock" in operating systems:

```
Prozess P1:              Prozess P2:
Drucker.P                Scanner.P
Scanner.P                Drucker.P
Aufgabe bearbeiten       Aufgabe bearbeiten
Drucker.V                Scanner.V
Scanner.V                Drucker.V
```

When P1 has occupied the printer and P2 the scanner, both processes wait for the other resource and cannot proceed.

### Necessary Conditions for Deadlocks

For a deadlock to occur, four conditions must be fulfilled simultaneously (Coffman/Elphick/Shoshani 1971):

1. **Mutual Exclusion:** At least one resource must be used exclusively by each involved process.
2. **Hold and Wait:** Processes already hold resources while waiting for more.
3. **No Preemption:** Resources cannot be forcibly taken away from a process.
4. **Circular Wait:** There exists a circular chain of processes in which each process waits for a resource held by the next process in the chain.

These conditions, also known as the Coffman conditions, are necessary but not sufficient for a deadlock to occur. This means that a deadlock can only occur if all four conditions are fulfilled, but it does not necessarily have to occur, even if all conditions are fulfilled.

:::image{src="../media/deadlock-bedingungen.svg" alt="The four Coffman conditions: mutual exclusion, hold and wait, no preemption, circular wait" caption="The four Coffman conditions — a deadlock requires all of them at once"}:::

:::quiz{src="03-17-deadlocks.quiz.json"}:::