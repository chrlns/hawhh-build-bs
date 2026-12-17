---
title: Deadlocks
chapter: 03-synchronisation
lesson: 03-17-deadlocks
order: 17
---
Ein Deadlock, auch als Verklemmung bezeichnet, ist ein Zustand in einem System mit mehreren Prozessen, bei dem eine Menge von Prozessen (mindestens zwei) blockiert ist und jeder Prozess auf ein Ereignis wartet, das nur ein anderer Prozess aus dieser Menge auslösen kann. Dieser Zustand führt zu einer Blockade des Systems, da keiner der beteiligten Prozesse fortschreiten kann.

Ein klassisches Beispiel für einen Deadlock ist das bereits erwähnte  „Philosophenproblem“.

Ein weiteres Beispiel ist der „Ressourcen-Deadlock“ in Betriebssystemen:

```
Prozess P1:              Prozess P2:
Drucker.P                Scanner.P
Scanner.P                Drucker.P
Aufgabe bearbeiten       Aufgabe bearbeiten
Drucker.V                Scanner.V
Scanner.V                Drucker.V
```

Wenn P1 den Drucker und P2 den Scanner belegt hat, warten beide Prozesse auf die jeweils andere Ressource und können nicht fortfahren.

### Notwendige Bedingungen für Deadlocks

Für das Auftreten eines Deadlocks müssen vier Bedingungen gleichzeitig erfüllt sein (Coffman/Elphick/Shoshani 1971):

1. **Wechselseitiger Ausschluss (Mutual Exclusion):** Mindestens eine Ressource muss exklusiv von jedem beteiligten Prozess genutzt werden.
2. **Halten und Warten (Hold and Wait):** Prozesse halten bereits Ressourcen, während sie auf weitere warten.
3. **Keine Verdrängung (No Preemption):** Ressourcen können einem Prozess nicht zwangsweise entzogen werden.
4. **Zirkuläres Warten (Circular Wait):** Es existiert eine zirkuläre Kette von Prozessen, bei der jeder auf eine Ressource wartet, die vom nächsten Prozess in der Kette gehalten wird.

Diese Bedingungen, auch als Coffman-Bedingungen bekannt, sind notwendig, aber nicht hinreichend für das Auftreten eines Deadlocks. Das bedeutet, dass ein Deadlock nur auftreten kann, wenn alle vier Bedingungen erfüllt sind, aber nicht zwangsläufig auftreten muss, selbst wenn alle Bedingungen erfüllt sind.

:::image{src="../media/deadlock-bedingungen.svg" alt="Die vier Coffman-Bedingungen: Gegenseitiger Ausschluss, Halten und Warten, Keine Verdrängung, Zirkuläres Warten" caption="Die vier Coffman-Bedingungen — ein Deadlock erfordert alle zugleich"}:::

:::quiz{src="03-17-deadlocks.quiz.json"}:::
