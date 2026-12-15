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

### Typisches Prozesslayout im Hauptspeicher

Jedem Prozess wird ein Adressraum im Hauptspeicher zugewiesen. Typischerweise ist dies ein *virtueller Adressraum* (siehe Abschnitt Virtueller Speicher), der für jeden Prozess einen eigenen und vollständigen Adressraum vorsieht. Das Layout eines Prozesses im Hauptspeicher folgt üblicherweise einer bestimmten Struktur, die verschiedene Segmente umfasst.

Diese Segmentierung dient der effizienten Verwaltung des Prozessspeichers und unterstützt wichtige Konzepte wie Datenschutz und Speicherisolation zwischen verschiedenen Prozessen. Wir werden auf die Speicherverwaltung in Kapitel Speicherverwaltung genauer eingehen.

Ein typisches Prozesslayout besteht aus folgenden Segmenten:

- Programmcode (Text/Code Segment): Enthält die ausführbaren Anweisungen des Programms, schreibgeschützt, aber ausführbarer Speicher
- Daten (Data Segment): Beinhaltet globale Variablen und statische Daten, initialisiert und nicht initialisiert (BSS Segment)
- Heap (Heap Segment): Bereich für dynamisch zur Laufzeit allokierten Speicher (`malloc()` und `free()`)
- Stack (Stack Segment): Speichert lokale Variablen, Aufruf- und Funktionsparameter und Rücksprungadressen sowie Programmargumente und Umgebungsvariablen
- Memory-mapped Regions: Bereiche, in den z. B. große Dateien oder Bibliotheksfunktionen eingeblendet werden können

Der Programmcode-Bereich ist in der Regel schreibgeschützt, während die anderen Segmente sowohl lesbar als auch beschreibbar sind. Zusätzlich können Segmente je nach Prozessorarchitektur als ausführbar oder nicht ausführbar markiert sein. Dies kann die Sicherheit erhöhen, da beispielsweise in den Stack eingeschleuster Code nicht ausgeführt werden kann (siehe Kapitel [Sicherheitsaspekte](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

Der Heap wächst auf manchen Architekturen von niedrigen zu hohen Adressen, während der Stack in entgegengesetzter Richtung wächst (siehe Abbildung Typisches Speicherlayout für C-Programme).

:::image{src="images/Memory-Layout-of-C-Program.png" alt="Typisches Speicherlayout für C-Programme (Quelle: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)" caption="Typisches Speicherlayout für C-Programme (Quelle: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)"}:::

### Implementierung von Prozessen: Prozesstabelle / Prozesskontrollblock (PCB)

Die Verwaltung von Prozessen durch das Betriebssystem erfolgt mittels spezieller Datenstrukturen, insbesondere der Prozesstabelle und des Prozesskontrollblocks (PCB). Die Prozesstabelle enthält für jeden aktiven Prozess einen Eintrag, der auf den zugehörigen PCB verweist. Der Prozesskontrollblock ist eine komplexe Datenstruktur, die alle relevanten Informationen über einen Prozess speichert.

In einem typischen Unix-System enthält der PCB unter anderem folgende Felder:

- Prozess-ID (PID), Eltern-PID (PPID), Benutzer-ID (UID), Gruppen-ID (GID)
- Prozesszustand (Running, Ready, Blocked, etc.) und Priorität
- Speicherverwaltung (Zeiger auf Text-, Daten-, Stack-Segmente, Page Tables)
- Dateiverwaltung (File Descriptor Table, Arbeitsverzeichnis, Root-Verzeichnis)
- Kontextinformationen (Registerinhalte vom letzten Kontext-Wechsel, Programmzähler, Stackpointer, FPU-Zustand)
- Scheduling-Informationen (Zeitquantum, letzte Ausführungszeit, CPU-Zeit)
- Signal-Handling (Signal-Masken, ausstehende Signale)
- Prozessgruppen-ID
- Accounting-Informationen (CPU-Zeit, Realzeit, Kindprozess-Zeiten)