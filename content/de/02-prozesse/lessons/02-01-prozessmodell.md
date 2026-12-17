---
title: Prozessmodell
chapter: 02-prozesse
lesson: 02-01-prozessmodell
order: 1
---
## Überblick

Prozesse sind ein fundamentales Konzept in modernen Betriebssystemen und bilden die Grundlage für die Ausführung von Programmen, was letztlich die Hauptaufgabe von Computersystemen ist.

Wir beginnen mit einer Betrachtung des Prozessmodells, das die Abstraktion eines laufenden Programms darstellt. Anschließend untersuchen wir die verschiedenen Zustände, die ein Prozess während seines Lebenszyklus durchlaufen kann, sowie die Mechanismen zur Prozesserzeugung.

Ein Fokus liegt auf dem Konzept der Threads, die als leichtgewichtige Prozesse eine effiziente Parallelisierung innerhalb eines Prozesses ermöglichen.

Die Implementierung von Prozessen und Threads in verschiedenen Betriebssystemen, insbesondere in Unix/Linux und Windows, wird ebenfalls behandelt. Dies gibt uns Einblicke in die praktischen Aspekte der Prozessverwaltung in realen Systemen.

Schließlich widmen wir uns dem Thema des Prozess-Schedulings. Wir werden verschiedene Scheduling-Algorithmen vorstellen und ihre Eignung für unterschiedliche Szenarien bewerten. Besondere Aufmerksamkeit wird dem Completely Fair Scheduler (CFS) gewidmet, der in modernen Linux-Systemen zum Einsatz kommt.

### Prozess als Abstraktion

Ein Prozess stellt eine Abstraktion in modernen Betriebssystemen dar. Er kann als ein Programm in Ausführung definiert werden, also eine aktive Instanz eines Programms, das auf einem Computer läuft. Ein Programm kann also in mehreren Prozessen aktiv sein. Weiter betrachtet ist ein Prozess eine Einheit, der Prozessorzeit zugewiesen werden kann und die vom Prozessor ausgeführt wird.

Diese Aktivitätseinheit lässt sich durch mehrere Komponenten charakterisieren:

- einen Ausführungsfaden, repräsentiert durch den Befehlszähler (Program Counter), der auf die gerade (oder als nächstes) auszuführende Instruktion verweist,
- einen Zustand, der sich aus den Inhalten der Prozessorregister und verschiedenen Systemtabellen ergibt,
- sowie zugewiesene Betriebsmittel wie CPU-Zeit, Arbeitsspeicher und geöffnete Dateien (Ressourcen).

Die Abstraktion des Prozesses ermöglicht es dem Betriebssystem, mehrere Programme quasi-parallel auszuführen, indem es die verfügbaren Ressourcen (insbesondere die CPU) dynamisch zwischen den aktiven Prozessen aufteilt. Dies ist die Grundlage für das Konzept des Mehrprogrammbetriebs.

:::quiz{src="02-01-prozessmodell.quiz.json"}:::
