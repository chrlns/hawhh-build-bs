---
title: Prozess-Scheduling
chapter: 02-prozesse
lesson: 02-05-prozess-scheduling
order: 5
---
Prozess-Scheduling ist eine wichtige Aufgabe von Betriebssystemem, die darauf abzielt, die verfügbaren Ressourcen, insbesondere die CPU-Zeit, effizient zwischen konkurrierenden Prozessen aufzuteilen. Der Prozess-Scheduler ist die Komponente des Betriebssystems, die entscheidet, welcher Prozess wann und für wie lange die CPU zugeteilt bekommt. Diese Entscheidungen haben einen großen Einfluss auf die Gesamtleistung und Effizienz des Systems.

Die Ziele des Prozess-Schedulings variieren je nach Art des Systems:

- Für alle Systeme: Fairness, Policy Enforcement und Balance
- Für Stapelverarbeitungssysteme: Maximierung des Durchsatzes und Minimierung der Turnaround-Zeit
- Für interaktive Systeme: Minimierung der Antwortzeit und Gewährleistung der Proportionalität
- Für Echtzeitsysteme: Einhaltung von Deadlines und Vorhersagbarkeit

Es ist wichtig zu beachten, dass es gemäß dem „No Free Lunch Theorem“ (Wolpert/Macready 1997) keinen universell optimalen Scheduling-Algorithmus gibt, der für alle Anwendungsfälle gleichermaßen geeignet ist. Daher müssen Scheduling-Strategien an die spezifischen Anforderungen des jeweiligen Systems angepasst werden.

### Scheduling-Algorithmen

Wir betrachten in diesem Abschnitt einige simple (oder gar historische) Scheduling-Algorithmen, um ein Gefühl dafür zu bekommen, wie die Algorithmen arbeiten und welche grundsätzlichen Probleme die Algorithmen lösen müssen.

#### First-Come First-Served (FCFS)

Der FCFS-Algorithmus ist ein einfacher, nicht-unterbrechender Scheduling-Algorithmus. Prozesse werden einfach in der Reihenfolge ihrer Ankunft in der Ready-Queue (Warteschlange für rechenbereite Prozesse) bearbeitet. Menschen kennen diesen Algorithmus aus ihrem Alltag, bspw. beim Warten an der Kasse im Supermarkt. Obwohl FCFS einfach zu implementieren ist, hat er den Nachteil, dass auch nur kurz laufende Prozesse möglicherweise lange auf ihre Ausführung warten müssen, wenn sie hinter einem langen Prozess in der Queue stehen. Dies kann zu einer ineffizienten Nutzung der CPU führen, insbesondere wenn I/O-intensive Prozesse auf CPU-intensive Prozesse folgen, denn in der Zeit, in welcher der I/O-intensive Prozesse auf Hardware wartet, könnte ja ein anderer Prozess rechnen. Es ist also nicht nur Gesamtdurchsatz der Rechenzeit suboptimal, auch werden die anderen Hardware-Ressourcen nicht optimal ausgelastet.

#### Shortest Job First (SJF)

SJF ist ein nicht-unterbrechender Algorithmus, der den Prozess mit der kürzesten erwarteten Ausführungszeit als nächstes auswählt. Dieser Ansatz minimiert die durchschnittliche Wartezeit für eine gegebene Menge von Prozessen. Allerdings setzt SJF voraus, dass die Ausführungszeiten der Prozesse im Voraus bekannt sind, was in der Praxis oft nicht der Fall ist (typischerweise nur auf Batch-Processing-Systemen wie Großrechnern oder Echtzeitsystemen). Zudem besteht die Gefahr, dass Prozesse mit langer Ausführungszeit verhungern, wenn ständig kürzere Jobs eintreffen. SJF alleine ist daher fast nie praktikabel, sofern nicht Regeln bspw. die Maximalwartezeit beschränken.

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

Das traditionelle UNIX-Scheduling basiert auf einem Multilevel-Feedback-Algorithmus mit Round-Robin innerhalb der einzelnen Prioritätsklassen. Die Prioritäten werden regelmäßig (typischerweise einmal pro Sekunde) neu berechnet, wobei der CPU-Verbrauch, ein „Nice“-Wert und eine Basisprioritätberücksichtigt werden. Dieses System bevorzugt interaktive Prozesse und erlaubt es Benutzern, die Priorität ihrer Prozesse durch Anpassung des Nice-Werts zu beeinflussen.

### Windows Scheduling

Windows NT verwendet ebenfalls ein Multilevel-Feedback-System mit 32 Prioritätsklassen, die in zwei Kategorien unterteilt sind: „Echtzeit“ (16-31) und „Variabel“ (0-15). Das System schedult Threads statt Prozesse. In der variablen Kategorie werden die Prioritäten dynamisch angepasst, wobei die Priorität eines Threads steigt, wenn er auf ein Ereignis wartet, und sinkt, wenn er eine ganze Zeitscheibe verbraucht. Windows bietet zudem APIs, die es Entwicklern ermöglichen, die Prioritäten von Prozessen und Threads zu steuern.