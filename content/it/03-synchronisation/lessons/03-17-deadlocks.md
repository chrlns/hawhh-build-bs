---
title: Deadlock
chapter: 03-synchronisation
lesson: 03-17-deadlocks
order: 17
machine_translated: true
---
Un deadlock, chiamato anche stallo (Verklemmung), è una condizione in un sistema con più processi in cui un insieme di processi (almeno due) è bloccato e ogni processo attende un evento che può essere provocato solo da un altro processo di tale insieme. Questa condizione porta a un blocco del sistema, poiché nessuno dei processi coinvolti può progredire.

Un esempio classico di deadlock è il già menzionato «problema dei filosofi».

Un altro esempio è il «deadlock di risorse» nei sistemi operativi:

```
Prozess P1:              Prozess P2:
Drucker.P                Scanner.P
Scanner.P                Drucker.P
Aufgabe bearbeiten       Aufgabe bearbeiten
Drucker.V                Scanner.V
Scanner.V                Drucker.V
```

Se P1 ha occupato la stampante e P2 lo scanner, entrambi i processi attendono la rispettiva altra risorsa e non possono procedere.

### Condizioni necessarie per i deadlock

Affinché si verifichi un deadlock, devono essere soddisfatte contemporaneamente quattro condizioni (Coffman/Elphick/Shoshani 1971):

1. **Mutua esclusione (mutual exclusion):** almeno una risorsa deve essere utilizzata in modo esclusivo da ciascun processo coinvolto.
2. **Tenere e attendere (hold and wait):** i processi detengono già risorse mentre attendono altre.
3. **Nessuna sottrazione (no preemption):** le risorse non possono essere sottratte forzatamente a un processo.
4. **Attesa circolare (circular wait):** esiste una catena circolare di processi, in cui ciascuno attende una risorsa che è detenuta dal processo successivo nella catena.

Queste condizioni, note anche come condizioni di Coffman, sono necessarie, ma non sufficienti, perché si verifichi un deadlock. Ciò significa che un deadlock può verificarsi solo se tutte e quattro le condizioni sono soddisfatte, ma non deve necessariamente verificarsi, anche se tutte le condizioni sono soddisfatte.

:::image{src="../media/deadlock-bedingungen.svg" alt="Le quattro condizioni di Coffman: mutua esclusione, tenere e attendere, nessuna sottrazione, attesa circolare" caption="Le quattro condizioni di Coffman — un deadlock le richiede tutte contemporaneamente"}:::

:::quiz{src="03-17-deadlocks.quiz.json"}:::