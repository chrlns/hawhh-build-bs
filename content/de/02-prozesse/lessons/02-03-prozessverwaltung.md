---
title: Prozesszustände und -verwaltung
chapter: 02-prozesse
lesson: 02-03-prozessverwaltung
order: 3
---
### Pseudo-Parallelität

In modernen Betriebssystemen wird die Illusion der Parallelität durch ein Konzept namens Pseudo-Parallelität oder Multiprogramming erzeugt. Dieses Konzept ermöglicht es, mehrere Prozesse scheinbar gleichzeitig auszuführen, auch wenn nur ein einzelner Prozessor zur Verfügung steht. Zwar stehen heute meist immer mehrere CPU-Kerne zur Verfügung, typischerweise ist aber die Anzahl von Prozessen deutlich größer als die Anzahl der CPU-Kerne. Es befinden sich also mehrere Prozesse gleichzeitig im Arbeitsspeicher und konkurrieren um die verfügbaren Betriebsmittel, insbesondere die CPU-Zeit. Das Betriebssystem führt einen regelmäßigen Wechsel des aktiven Prozesses durch, wobei bei jedem Wechsel die Registerinhalte, also der Prozesskontext, gesichert werden. Dieser Vorgang wird als Kontextwechsel bezeichnet. Die Zuteilung der CPU an einen Prozess erfolgt durch eine spezielle Komponente des Betriebssystems, den sogenannten Scheduler. Die Pseudo-Parallelität wird durch den schnellen Wechsel zwischen den Prozessen erreicht, der für den Benutzer in der Regel nicht wahrnehmbar ist ($< 50$ ms). Dies verbessert die wahrgenommene Systemleistung auf Kosten der Gesamteffizienz, da CPU-Zeit im Scheduler benötigt wird.

### Zustände von Prozessen

Während seiner Lebensdauer durchläuft ein Prozess verschiedene Zustände.

Die grundlegenden Zustände, die ein Prozess einnehmen kann, sind:

- Bereit (Ready): Der Prozess ist ausführbereit und wartet darauf, vom Scheduler der CPU zugeteilt zu werden.
- Rechnend (Running): Der Prozess wird aktuell von der CPU ausgeführt.
- Blockiert (Waiting): Der Prozess wartet auf ein Ereignis, beispielsweise den Abschluss einer I/O-Operation.

Zusätzlich zu diesen Hauptzuständen gibt es noch die Zustände „Erzeugt“ (bei der Prozesserstellung) und „Terminiert“ (bei Prozessende). Der Übergang zwischen diesen Zuständen wird vom Betriebssystem gesteuert und basiert auf Scheduling-Entscheidungen und Systemereignissen. Ein Prozess im Zustand „Bereit“ kann durch den Scheduler ausgewählt und in den Zustand „Rechnend“ versetzt werden. Ein rechnender Prozess kann entweder durch einen Zeitscheibenablauf (Preemption) wieder in den Zustand „Bereit“ versetzt oder durch eine blockierende Operation in den Zustand „Blockiert“ übergehen. Sobald das erwartete Ereignis eintritt, wechselt ein blockierter Prozess zurück in den Zustand „Bereit“.

:::image{src="../media/prozess-zustandsdiagramm.svg" alt="Zustandsdiagramm: Neu, Bereit, Rechnend, Blockiert, Beendet mit Transitionen" caption="Das Zustandsmodell eines Prozesses im Überblick"}:::

### Prozesserzeugung

Die Erzeugung neuer Prozesse geschieht in Betriebssystemen ständig und aus verschiedenen Gründen. Zu den Hauptgründen zählen die Systeminitialisierung beim Booten, bei der initiale Prozesse wie Vordergrundprozesse für Benutzerinteraktionen und Hintergrundprozesse (Daemons oder Services) gestartet werden. Weitere Anlässe sind Systemaufrufe durch laufende Prozesse, Benutzeranforderungen durch das Starten von Programmen und die Initiierung von Batch-Jobs in stapelverarbeitenden Systemen. Die Implementierung der Prozesserzeugung erfolgt in der Regel durch einen Systemaufruf.

:::quiz{src="02-03-prozessverwaltung.quiz.json"}:::
