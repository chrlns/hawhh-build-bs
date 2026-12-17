---
title: Bemerkungen zu einzelnen Hardware-Komponenten
chapter: 06-eingabeausgabe
lesson: 06-05-hardware-komponenten
order: 5
---
Die Betrachtung spezifischer Hardware-Komponenten ist für das Verständnis moderner Betriebssysteme wichtig, da diese Komponenten maßgeblich die Leistungsfähigkeit und Funktionalität des Gesamtsystems beeinflussen. In diesem Abschnitt werden wir uns mit Festspeichern, Uhren und Timern sowie Ausgabegeräten befassen und deren Bedeutung für Betriebssysteme erörtern.

### Festspeicher

Festspeicher bilden das Rückgrat der persistenten Datenspeicherung in Computersystemen. Sie lassen sich grob in zwei Kategorien einteilen: mechanische Festplatten und Solid-State-Drives (SSDs).

#### Mechanische Festplatten

Mechanische Festplatten, auch als Hard Disk Drives (HDDs) bekannt, basieren auf rotierenden magnetischen Scheiben. Der Zugriff auf Daten erfolgt über bewegliche Lese-/Schreibköpfe, was zu charakteristischen Zugriffszeiten und Übertragungsraten führt, die durch die Mechanik begrenzt werden.

Der Zugriff auf Festplatten erfordert komplexe Algorithmen, die Faktoren wie Spurposition, Sektornummer und Kopfbewegungen berücksichtigen müssen. Betriebssysteme implementieren oft Scheduling-Algorithmen wie SCAN oder C-SCAN, um die Effizienz der Festplattenzugriffe zu optimieren.

#### Solid-State-Drives (SSDs)

Solid-State-Drives repräsentieren eine neuere Generation von Speichermedien, die auf Flash-Speichertechnologie basieren. Im Gegensatz zu HDDs haben SSDs keine beweglichen Teile, was zu deutlich geringeren Zugriffszeiten und höheren Übertragungsraten führt.

SSDs bieten wahlfreien Zugriff auf Daten, was die Implementierung von Zugriffsmechanismen vereinfacht. Allerdings stellen sie neue Herausforderungen an das Betriebssystem, insbesondere im Bereich des Wear-Leveling. Da Speicherzellen bei SSDs eine begrenzte Anzahl von Schreibzyklen aufweisen, müssen Controller-Algorithmen eine homogene Verteilung der Schreibzugriffe sicherstellen, um die Lebensdauer des Mediums zu maximieren.

### Uhren und Timer

Uhren und Timer sind für folgende Aspekte des Betriebssystems von entscheidender Bedeutung:

- Prozess-Scheduling: Zeitscheiben für Prozesse werden durch Timer kontrolliert.
- Verwaltung von Wartezeiten auf Hardware-Ressourcen
- Steuerung der Bildwiederholrate bei grafischen Ausgaben
- Synchronisation von Prozessen und Threads
- Balancieren von Warteschlangen im System

Betriebssysteme unterscheiden dabei zwischen absoluter Zeit (Systemzeit) und relativer Zeit (Zeitintervalle für spezifische Operationen).

#### Implementierung in Linux

Im Linux-Kernel wird Zeit primär durch den System-Timer-Interrupt gemessen. Dieser Interrupt wird mit einer festen Frequenz ausgelöst, die als *Tick-Rate* bezeichnet wird und durch die Konstante HZ definiert ist. Typische Werte für HZ liegen zwischen 100 und 1000 Hz, abhängig von der Systemarchitektur und Konfiguration.

Der Timer-Interrupt erfüllt mehrere wichtige Aufgaben:

- Aktualisierung der System-Uptime und der Systemuhr
- Balancieren der Run-Queues auf Multiprozessor-Systemen
- Überprüfung der Zeitscheiben von Prozessen und Initiierung von Taskwechseln
- Starten von anderen, software-basierten Timern
- Aktualisierung von Systemstatistiken

Die Wahl der optimalen Tick-Rate ist ein Kompromiss zwischen Genauigkeit der Zeitmessung und Systemoverhead durch häufige Interrupts. Bei einer hohen Tick-Rate laufen die Timer genauer ab, das System reagiert interaktiver auf externe Eingaben; der Gesamtdurchsatz wird durch den höheren Interrupt-Overhead allerdings geringer sein. Bei einer niedrigen Tick-Rate laufen Timer zunehmend ungenauer ab und das System reagiert nicht mehr so interaktiv. Dafür wird der Gesamtdurchsatz bei rechenintensiven Prozessen höher sein.

:::quiz{src="06-05-hardware-komponenten.quiz.json"}:::
