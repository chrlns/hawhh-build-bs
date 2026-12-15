---
title: Prozesszustände und -verwaltung
chapter: 02-prozesse
lesson: 02-02-prozessverwaltung
order: 2
---
### Pseudo-Parallelität

In modernen Betriebssystemen wird die Illusion der Parallelität durch ein Konzept namens Pseudo-Parallelität oder Multiprogramming erzeugt. Dieses Konzept ermöglicht es, mehrere Prozesse scheinbar gleichzeitig auszuführen, auch wenn nur ein einzelner Prozessor zur Verfügung steht. Zwar stehen heute meist immer mehrere CPU-Kerne zur Verfügung, typischerweise ist aber die Anzahl von Prozessen deutlich Größer als die Anzahl der CPU-Kerne. Es befinden sich also mehrere Prozesse gleichzeitig im Arbeitsspeicher und konkurrieren um die verfügbaren Betriebsmittel, insbesondere die CPU-Zeit. Das Betriebssystem führt einen regelmäßigen Wechsel des aktiven Prozesses durch, wobei bei jedem Wechsel die Registerinhalte, also der Prozesskontext, gesichert werden. Dieser Vorgang wird als Kontextwechsel bezeichnet. Die Zuteilung der CPU an einen Prozess erfolgt durch eine spezielle Komponente des Betriebssystems, den sogenannten Scheduler. Die Pseudo-Parallelität wird durch den schnellen Wechsel zwischen den Prozessen erreicht, der für den Benutzer in der Regel nicht wahrnehmbar ist ($< 50$ ms). Dies verbessert die wahrgenommene Systemleistung auf Kosten der Gesamteffizient, da CPU-Zeit im Scheduler benötigt wird.

### Zustände von Prozessen

Während seiner Lebensdauer durchläuft ein Prozess verschiedene Zustände.

Die grundlegenden Zustände, die ein Prozess einnehmen kann, sind:

- Bereit (Ready): Der Prozess ist ausführbereit und wartet darauf, vom Scheduler der CPU zugeteilt zu werden.
- Rechnend (Running): Der Prozess wird aktuell von der CPU ausgeführt.
- Blockiert (Waiting): Der Prozess wartet auf ein Ereignis, beispielsweise den Abschluss einer I/O-Operation.

Zusätzlich zu diesen Hauptzuständen gibt es noch die Zustände „Erzeugt“ (bei der Prozesserstellung) und „Terminiert“ (bei Prozessende). Der Übergang zwischen diesen Zuständen wird vom Betriebssystem gesteuert und basiert auf Scheduling-Entscheidungen und Systemereignissen. Ein Prozess im Zustand „Bereit“ kann durch den Scheduler ausgewählt und in den Zustand „Rechnend“ versetzt werden. Ein rechnender Prozess kann entweder durch einen Zeitscheibenablauf (Preemption) wieder in den Zustand „Bereit“ versetzt oder durch eine blockierende Operation in den Zustand „Blockiert“ übergehen. Sobald das erwartete Ereignis eintritt, wechselt ein blockierter Prozess zurück in den Zustand „Bereit“.

### Prozesserzeugung

Die Erzeugung neuer Prozesse geschieht in Betriebssystemen ständig und aus verschiedenen Gründen. Zu den Hauptgründen zählen die Systeminitialisierung beim Booten, bei der initiale Prozesse wie Vordergrundprozesse für Benutzerinteraktionen und Hintergrundprozesse (Daemons oder Services) gestartet werden. Weitere Anlässe sind Systemaufrufe durch laufende Prozesse, Benutzeranforderungen durch das Starten von Programmen und die Initiierung von Batch-Jobs in stapelverarbeitenden Systemen. Die Implementierung der Prozesserzeugung erfolgt in der Regel durch einen Systemaufruf.

### Prozesshierarchien

In Unix-Systemen bilden Prozesse eine hierarchische Struktur. Jeder Prozess hat eine eindeutige Prozess-ID (PID) und ist, mit Ausnahme des init-Prozesses (PID 1 oder 0), das Kind eines anderen Prozesses. Diese Eltern-Kind-Beziehung bleibt während der gesamten Lebensdauer der Prozesse bestehen. Die Prozesshierarchie in Unix beginnt mit dem init-Prozess, der während der Systeminitialisierung als erster Prozess gestartet wird. Alle anderen Prozesse sind direkte oder indirekte Nachkommen dieses init-Prozesses. Diese Hierarchie ermöglicht eine strukturierte Verwaltung von Prozessen und unterstützt Konzepte wie Prozessgruppen.

Doch was passiert mit den Kindprozessen, wenn ein Elternprozess beendet wird? Dies ist kein Problem: Wenn ein Elternprozess beendet wird, werden seine Kindprozesse in der Regel dem init-Prozess zugeordnet.

### Prozessterminierung

Die Beendigung eines Prozesses, auch als Prozessterminierung bezeichnet, kann aus verschiedenen Gründen erfolgen. Grundsätzlich unterscheidet man zwischen freiwilliger und unfreiwilliger Terminierung. Eine freiwillige Terminierung tritt ein, wenn ein Prozess seine Aufgabe erfolgreich abgeschlossen hat oder wenn er selbst einen Fehler erkannt hat und sich daraufhin beendet. Unfreiwillige Terminierung kann durch das Betriebssystem aufgrund schwerwiegender Fehler (z. B. Speicherzugriffsverletzungen) oder durch andere Prozesse mittels spezieller Systemaufrufe (wie `kill`[^fn1] in UNIX oder `TerminateProcess`[^fn2] in Windows) ausgelöst werden. Bei der Terminierung eines Prozesses werden alle vom Prozess belegten Ressourcen freigegeben, einschließlich des Arbeitsspeichers, geöffneter Dateien und I/O-Puffer. Das Betriebssystem stellt sicher, dass alle Kindprozesse des terminierten Prozesses entweder beendet oder einem anderen Prozess (typischerweise dem init-Prozess) zugeordnet werden, um verwaiste Prozesse zu vermeiden.

[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess