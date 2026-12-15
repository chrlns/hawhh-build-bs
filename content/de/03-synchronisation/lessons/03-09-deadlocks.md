---
title: Deadlocks
chapter: 03-synchronisation
lesson: 03-09-deadlocks
order: 9
---
Ein Deadlock, auch als Verklemmung bezeichnet, ist ein Zustand in einem System mit mehreren Prozessen, bei dem eine Menge von Prozessen (mindestens zwei) blockiert ist und jeder Prozess auf ein Ereignis wartet, das nur ein anderer Prozess aus dieser Menge auslösen kann. Dieser Zustand führt zu einer Blockade des Systems, da keiner der beteiligten Prozesse fortschreiten kann.

Ein klassisches Beispiel für einen Deadlock ist das bereits erwähnte  „Philosophenproblem".

Ein weiteres Beispiel ist der „Ressourcen-Deadlock" in Betriebssystemen:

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

### Strategien gegen Deadlocks

Es gibt vier Hauptstrategien im Umgang mit Deadlocks.

#### Deadlock-Verhinderung

Diese Strategie zielt darauf ab, mindestens eine der vier notwendigen Bedingungen für Deadlocks strukturell unmöglich zu machen:

- **Aufhebung des wechselseitigen Ausschlusses:** Dies ist oft nicht möglich, da viele Ressourcen exklusiven Zugriff erfordern.
- **Verhinderung von „Hold and Wait":** Prozesse müssen alle benötigten Ressourcen auf einmal anfordern. Dies kann zu ineffizienter Ressourcennutzung führen.
- **Einführung von Verdrängung:** Ressourcen können Prozessen zwangsweise entzogen werden. Dies ist für viele Ressourcentypen nicht praktikabel.
- **Vermeidung zirkulären Wartens:** Ressourcen werden in einer festen Reihenfolge angefordert. Dies kann die Flexibilität des Systems einschränken, ist aber oft die einzig praktikable Möglichkeit bei der Programmierung.

#### Deadlock-Vermeidung

Bei dieser Strategie wird das System kontinuierlich überwacht, um sicherzustellen, dass es nie in einen unsicheren Zustand gerät, der zu einem Deadlock führen könnte. Ein bekannter Algorithmus hierfür ist der Bankier-Algorithmus von Dijkstra:

- Der Algorithmus prüft bei jeder Ressourcenanforderung, ob die Zuteilung zu einem unsicheren Zustand führen würde.
- Ein Zustand gilt als sicher, wenn es eine Reihenfolge gibt, in der alle Prozesse ihre maximalen Ressourcenanforderungen erfüllen und terminieren können.
- Ressourcen werden nur zugeteilt, wenn der resultierende Zustand sicher ist.

Der Bankier-Algorithmus erfordert jedoch Vorabwissen über die maximalen Ressourcenanforderungen aller Prozesse, was in der Praxis oft nicht verfügbar ist.

#### Deadlock-Entdeckung und -Behebung

Diese Strategie erlaubt das Auftreten von Deadlocks, versucht sie aber zu erkennen und aufzulösen:

- **Entdeckung:** Das System wird periodisch oder bei Verdacht auf einen Deadlock analysiert, oft mit Hilfe von Ressourcen-Allokationsgraphen oder Varianten des Bankier-Algorithmus.
- **Behebung:** Nach der Entdeckung eines Deadlocks können verschiedene Maßnahmen ergriffen werden:
  - Abbruch eines oder mehrerer beteiligter Prozesse
  - Zwangsweiser Entzug von Ressourcen
  - Rollback von Prozessen zu einem früheren, sicheren Zustand

#### Betriebssystem-Heuristiken

In der Praxis verwenden viele Betriebssysteme heuristische Ansätze, um Deadlocks zu vermeiden oder ihre Auswirkungen zu minimieren:

- Zeitliche Begrenzung für Ressourcenbelegungen
- Priorisierung von Prozessen
- Verwendung von Ressourcen-Managern (z. B. Spooling für Drucker)
- Regelmäßiges Überprüfen und Beenden von lange blockierten Prozessen

Diese Heuristiken bieten keine Garantie gegen Deadlocks, können aber in vielen praktischen Szenarien effektiv sein.

Zusammenfassend lässt sich sagen, dass die Wahl der Deadlock-Strategie von den spezifischen Anforderungen und Eigenschaften des Systems abhängt. Während Deadlock-Verhinderung und -Vermeidung in sicherheitskritischen Systemen bevorzugt werden können, sind in vielen allgemeinen Anwendungen heuristische Ansätze aufgrund ihrer Flexibilität und geringeren Overhead oft praktikabler.