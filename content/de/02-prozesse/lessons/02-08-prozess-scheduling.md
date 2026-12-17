---
title: Prozess-Scheduling
chapter: 02-prozesse
lesson: 02-08-prozess-scheduling
order: 8
---
Prozess-Scheduling ist eine wichtige Aufgabe von Betriebssystemen, die darauf abzielt, die verfügbaren Ressourcen, insbesondere die CPU-Zeit, effizient zwischen konkurrierenden Prozessen aufzuteilen. Der Prozess-Scheduler ist die Komponente des Betriebssystems, die entscheidet, welcher Prozess wann und für wie lange die CPU zugeteilt bekommt. Diese Entscheidungen haben einen großen Einfluss auf die Gesamtleistung und Effizienz des Systems.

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

SJF ist ein nicht-unterbrechender Algorithmus, der den Prozess mit der kürzesten erwarteten Ausführungszeit als nächstes auswählt. Dieser Ansatz minimiert die durchschnittliche Wartezeit für eine gegebene Menge von Prozessen. Allerdings setzt SJF voraus, dass die Ausführungszeiten der Prozesse im Voraus bekannt sind, was in der Praxis oft nicht der Fall ist (typischerweise nur auf Batch-Processing-Systemen wie Großrechnern; in Echtzeitsystemen kommt stattdessen die unterbrechbare Variante Shortest Remaining Time Next zum Einsatz, siehe nächste Lektion). Zudem besteht die Gefahr, dass Prozesse mit langer Ausführungszeit verhungern, wenn ständig kürzere Jobs eintreffen. SJF alleine ist daher fast nie praktikabel, sofern nicht Regeln bspw. die Maximalwartezeit beschränken.

:::image{src="../media/scheduling-gantt.svg" alt="Gantt-Diagramm: FCFS mit langer Wartezeit im Konvoi gegenüber SJF mit kurzen Jobs zuerst" caption="Warum SJF eine kleinere mittlere Wartezeit ergibt als FCFS (Beispielwerte)"}:::

:::quiz{src="02-08-prozess-scheduling.quiz.json"}:::
