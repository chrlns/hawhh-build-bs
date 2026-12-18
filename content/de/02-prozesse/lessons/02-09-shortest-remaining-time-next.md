---
title: Shortest Remaining Time Next
chapter: 02-prozesse
lesson: 02-09-shortest-remaining-time-next
order: 9
---
#### Shortest Remaining Time Next

Dies ist eine unterbrechende Variante des SJF-Algorithmus. Hier wird der Prozess mit der kürzesten verbleibenden Ausführungszeit ausgewählt. Wenn ein neuer Prozess eintrifft, wird dessen Ausführungszeit mit der verbleibenden Zeit des aktuell laufenden Prozesses verglichen. Ist die Zeit des neuen Prozesses kürzer, wird der laufende Prozess unterbrochen. Dieser Algorithmus optimiert die Antwortzeit für kurze Prozesse, kann aber ebenfalls zum Verhungern von längeren Prozessen führen.

#### Round-Robin

Round-Robin ist ein weit verbreiteter Algorithmus für interaktive Systeme. Jedem Prozess wird eine feste Zeitscheibe (Quantum) zugewiesen. Wenn diese abläuft, wird der Prozess unterbrochen und an das Ende der Ready-Queue verschoben. Dieser Ansatz gewährleistet Fairness und verhindert die Monopolisierung der CPU durch einzelne Prozesse. Die optimale Wahl der Quantum-Größe ist wichtig: Zu kurze Zeitscheiben führen zu übermäßigem Overhead durch häufige Kontextwechsel, während zu lange Zeitscheiben die Antwortzeit (Interaktivität) für kurze Prozesse verschlechtern.

Round-Robin wird oftmals in der einen oder anderen Variante eingesetzt, oft in Verbindung mit Prioritätsklassen.

:::info{title="Unterbrechung von laufenden Prozessen"}
Wie unterbricht das Betriebssystem einen laufenden Prozess?
Dies ist mit einem Timer-Interrupt möglich: der Kernel programmiert den Timer auf die Länge des Quantums und der Interrupt-Handler des Timers sorgt dafür, dass der Scheduler aufgerufen wird. Der Scheduler kann dann den nächsten Prozess auswählen.

Es muss natürlich sichergestellt sein, dass der laufende Prozess die Interrupts nicht deaktivieren oder verändern kann. Im User Mode ist ihm das nicht möglich.
:::

#### Prioritätsbasiertes Scheduling

Bei diesem Ansatz wird jedem Prozess eine Priorität zugewiesen. Der Scheduler wählt stets den Prozess mit der höchsten Priorität aus. Prioritäten können statisch (fest zugewiesen) oder dynamisch (während der Laufzeit angepasst) sein oder eine Kombination aus beidem (fest Basispriorität mit dynamischer Komponente). Oft wird innerhalb einer Prioritätsklasse das Round-Robin-Verfahren angewendet. Eine Erweiterung dieses Konzepts ist das Multilevel Feedback Queueing, bei dem Prozesse basierend auf ihrem Verhalten zwischen verschiedenen Prioritätsklassen wechseln können.

### Traditionelles UNIX-Scheduling

Das traditionelle UNIX-Scheduling basiert auf einem Multilevel-Feedback-Algorithmus mit Round-Robin innerhalb der einzelnen Prioritätsklassen. Die Prioritäten werden regelmäßig (typischerweise einmal pro Sekunde) neu berechnet, wobei der CPU-Verbrauch, ein „Nice“-Wert und eine Basispriorität berücksichtigt werden. Dieses System bevorzugt interaktive Prozesse und erlaubt es Benutzern, die Priorität ihrer Prozesse durch Anpassung des Nice-Werts zu beeinflussen.

### Windows Scheduling

Windows NT verwendet ebenfalls ein Multilevel-Feedback-System mit 32 Prioritätsklassen, die in zwei Kategorien unterteilt sind: „Echtzeit“ (16-31) und „Variabel“ (0-15). Das System schedult Threads statt Prozesse. In der variablen Kategorie werden die Prioritäten dynamisch angepasst, wobei die Priorität eines Threads steigt, wenn er auf ein Ereignis wartet, und sinkt, wenn er eine ganze Zeitscheibe verbraucht. Windows bietet zudem APIs, die es Entwicklern ermöglichen, die Prioritäten von Prozessen und Threads zu steuern.

:::quiz{src="02-09-shortest-remaining-time-next.quiz.json"}:::
