---
title: Threads
chapter: 02-prozesse
lesson: 02-05-threads
order: 5
---
Threads, auch als „leichtgewichtige Prozesse“ bezeichnet, stellen eine weitere Abstraktion in modernen Betriebssystemen dar. Ein Thread kann als ein unabhängiger Subprozess definiert werden, der innerhalb eines normalen Prozesses (Programms) abläuft. Im Gegensatz zu vollständigen Prozessen teilen sich alle Threads eines Prozesses denselben Adressraum, was ihnen ermöglicht, auf gemeinsame Variablen und Ressourcen zuzugreifen. Jeder Thread verfügt über einen eigenen Programmzähler, Stack sowie Zustandsinformationen, was als eigener „Ausführungsfaden“ (daher auch der Begriff *Thread*) bezeichnet wird.

### Unterschiede zwischen Prozessen und Threads

Threads haben gegenüber Prozessen einige Vorteile:

- Vereinfachte Programmierung paralleler Aktionen innerhalb eines Anwendungsprogramms: es ist in vielen Programmiersprachen einfacher innerhalb des Prozesses neue Threads zu starten und mit ihnen zusammenzuarbeiten (etwa die Klasse `Thread` in Java).
- Effiziente Zusammenarbeit über den gemeinsamen Speicher des Prozesses: da sich alle Threads den Adressraum des übergeordneten Prozesses teilen, können beispielsweise Variablen gemeinsam verwendet werden. Auch wenn hier Synchronisationsstrukturen eingesetzt werden müssen, ist diese Art der Kooperation für viele Problemstellungen effizienter als auf Prozessebene (z. B. über Pipes).
- Beschleunigte Ausführung paralleler Aktionen durch schnellere Thread-Erzeugung und -Beendigung im Vergleich zu Prozessen: da bei der Erzeugung von Threads weniger Speicherbereiche (nur Stack) reserviert werden müssen, ist die Erzeugung von Threads oft schneller als von neuen Prozessen.
- Schnelleres Umschalten zwischen Threads eines Prozesses als zwischen verschiedenen Prozessen: der Kontextwechsel zwischen Threads eines Prozesses gelingt etwas schneller, da im Prozessor im Grunde nur der Programmzähler, Stackpointer und die anderen Register gewechselt werden müssen.

Obwohl Threads und Prozesse beide Ausführungseinheiten darstellen, gibt es noch diese Aspekte zu beachten:

- Ressourcennutzung: Ein Prozess ist ein Container für Ressourcen und kann mehrere Threads enthalten. Threads innerhalb eines Prozesses teilen sich diese Ressourcen, einschließlich des Adressraums, geöffneter Dateien und Systemressourcen.
- Isolierung: Prozesse bieten eine stärkere Isolierung, da ein Fehler in einem Prozess in der Regel nicht direkt andere Prozesse beeinflusst. Bei Threads kann ein Fehler in einem Thread den gesamten Prozess beeinträchtigen.

Eine hilfreiche Analogie zur Veranschaulichung des Verhältnisses zwischen Prozessen und Threads ist der Vergleich mit einem Haus (Prozess) und seinen Bewohnern (Threads). Das Haus stellt die Einrichtungen (Ressourcen) für seine Bewohner bereit, während die Bewohner diese gemeinsam nutzen und innerhalb des Hauses agieren.

:::quiz{src="02-05-threads.quiz.json"}:::
