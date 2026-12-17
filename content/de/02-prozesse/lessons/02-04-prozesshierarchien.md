---
title: Prozesshierarchien
chapter: 02-prozesse
lesson: 02-04-prozesshierarchien
order: 4
---
### Prozesshierarchien

In Unix-Systemen bilden Prozesse eine hierarchische Struktur. Jeder Prozess hat eine eindeutige Prozess-ID (PID) und ist, mit Ausnahme des init-Prozesses (PID 1 oder 0), das Kind eines anderen Prozesses. Diese Eltern-Kind-Beziehung bleibt während der gesamten Lebensdauer der Prozesse bestehen. Die Prozesshierarchie in Unix beginnt mit dem init-Prozess, der während der Systeminitialisierung als erster Prozess gestartet wird. Alle anderen Prozesse sind direkte oder indirekte Nachkommen dieses init-Prozesses. Diese Hierarchie ermöglicht eine strukturierte Verwaltung von Prozessen und unterstützt Konzepte wie Prozessgruppen.

Doch was passiert mit den Kindprozessen, wenn ein Elternprozess beendet wird? Dies ist kein Problem: Wenn ein Elternprozess beendet wird, werden seine Kindprozesse in der Regel dem init-Prozess zugeordnet.

### Prozessterminierung

Die Beendigung eines Prozesses, auch als Prozessterminierung bezeichnet, kann aus verschiedenen Gründen erfolgen. Grundsätzlich unterscheidet man zwischen freiwilliger und unfreiwilliger Terminierung. Eine freiwillige Terminierung tritt ein, wenn ein Prozess seine Aufgabe erfolgreich abgeschlossen hat oder wenn er selbst einen Fehler erkannt hat und sich daraufhin beendet. Unfreiwillige Terminierung kann durch das Betriebssystem aufgrund schwerwiegender Fehler (z. B. Speicherzugriffsverletzungen) oder durch andere Prozesse mittels spezieller Systemaufrufe (wie `kill`[^fn1] in UNIX oder `TerminateProcess`[^fn2] in Windows) ausgelöst werden. Bei der Terminierung eines Prozesses werden alle vom Prozess belegten Ressourcen freigegeben, einschließlich des Arbeitsspeichers, geöffneter Dateien und I/O-Puffer. Das Betriebssystem stellt sicher, dass alle Kindprozesse des terminierten Prozesses entweder beendet oder einem anderen Prozess (typischerweise dem init-Prozess) zugeordnet werden, um verwaiste Prozesse zu vermeiden.


[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess

:::quiz{src="02-04-prozesshierarchien.quiz.json"}:::
