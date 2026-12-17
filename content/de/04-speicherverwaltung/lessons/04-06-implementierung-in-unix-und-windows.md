---
title: Implementierung in Unix und Windows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
---
### Implementierung in Unix und Windows

Die Implementierung des virtuellen Speichers variiert zwischen verschiedenen Betriebssystemen, hier beispielhaft die Unterschiede zwischen Unix und Windows, die jeweils unterschiedliche Ansätze verfolgen.

In Unix-basierten Systemen:

- Verwendung einer globalen Ersetzungsstrategie
- Einsatz eines „Page Daemon“, der periodisch den Speicherzustand überprüft und bei Bedarf Seiten auslagert
- Nutzung eines modifizierten Clock-Algorithmus für die Seitenersetzung
- Implementierung eines „Swapper“-Prozesses, der ganze Prozesse ein- und auslagert, um den Speicherdruck zu regulieren

In Windows:

- Verwendung einer lokalen Ersetzungsstrategie basierend auf dem *Working Set* Modell
- Jeder Prozess hat ein minimales und maximales Working Set
- Einsatz eines „Balance Set Manager“, der periodisch den Systemzustand überprüft
- Implementierung eines „Working Set Manager“, der die Größe der Working Sets der Prozesse anpasst
- Kombination von Working Set und Page Fault Frequency Strategien für eine adaptive Speicherzuteilung

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::
