---
title: Bemerkungen zu einzelnen Hardware-Komponenten
chapter: 06-eingabeausgabe
lesson: 06-03-hardware-komponenten
order: 3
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

Die Wahl der optimalen Tick-Rate ist ein Kompromiss zwischen Genauigkeit der Zeitmessung und Systemoverhead durch häufige Interrupts. Ist die Tick-Rate niedrig, laufen die Timer mit hoher Genauigkeit, das System reagiert interaktiver, allerdings wird der Gesamtdurchsatz des Systems verringert sein. Bei einer eher hohe Tick-Rate laufen Timer zunehmend ungenauer und das System reagiert nicht mehr so interaktiv auf externe Eingaben. Dafür wird der Gesamtdurchsatz bei rechenintensiven Prozessen höher sein.

### Ausgabegeräte

Ausgabegeräte sind die primäre Schnittstelle zwischen Computer und Benutzer. Wir betrachten hier sowohl textbasierte als auch grafische Ausgabemethoden.

#### Textmodus-Ausgabe

Der Textmodus ist eine grundlegende Form der Ausgabe, die auch heute noch in vielen Systemen, insbesondere während des Bootvorgangs oder in Konsolenumgebungen, verwendet wird. Auf x86-PCs wird typischerweise der VGA Mode 3 verwendet, der eine Auflösung von 80x25 Zeichen bietet.

Der Textmodus-Bildschirmspeicher ist in der Regel ein linearer Puffer, der bei x86-Systemen ab der Adresse 0xB8000 beginnt. Jedes Zeichen wird durch zwei Bytes repräsentiert: ein Byte für den ASCII-Code und ein Byte für Attribute wie Vorder- und Hintergrundfarbe.

#### Grafische Benutzeroberflächen

Moderne Betriebssysteme verwenden überwiegend grafische Benutzeroberflächen (GUIs). Diese basieren auf dem Konzept des Framebuffers, einem linearen Speicherbereich, in dem jedes Pixel durch seine Farbwerte repräsentiert wird. Der Framebuffer wird dabei per MMIO in den virtuellen Adressraum eingeblendet und kann mit normalen Kopieroperationen beschrieben werden.

Ein typisches Farbschema ist RGB, bei dem jedes Pixel durch drei Byte (für Rot, Grün und Blau) dargestellt wird. Der Framebuffer wird periodisch in den Grafikspeicher der Grafikkarte kopiert, um die Anzeige zu aktualisieren.

Komplexere GUI-Systeme wie das X-Window-System bieten zusätzliche Abstraktionsebenen, die es mehreren Anwendungen ermöglichen, gleichzeitig auf den Bildschirm zu zeichnen, ohne sich gegenseitig zu beeinflussen.

#### Grafikkarten und ihre Architektur

Moderne Grafikkarten sind hochkomplexe Systeme, die weit über die einfache Pixeldarstellung hinausgehen. Sie sind verantwortlich für:

- Rendering von 2D- und 3D-Grafiken
- Ausführung von SIMD-Berechnungen, insbesondere für Shader in 3D-Anwendungen oder für Training und Inferenz von KI-Modellen
- Hardware-beschleunigte Video-Codierung und -Decodierung

Die Programmierung von Grafikkarten erfolgt über spezialisierte APIs wie OpenGL, Vulkan oder DirectX. Diese Schnittstellen abstrahieren die komplexe Hardware-Architektur und ermöglichen es Entwicklern, die Leistungsfähigkeit moderner GPUs effizient zu nutzen. Vulkan ist dabei nur eine sehr dünne Abstraktionsschicht und ermöglicht (und erzwingt) einen sehr feingranularen Zugriff auf die Hardware.

Die Integration von Grafikkarten in das Betriebssystem geht weit über das traditionelle Konzept von Block- oder Character-Devices hinaus. Moderne Grafikbeschleuniger verfügen neben dem Videospeicher auch über eigene Hilfsprozessoren, auf denen speziell angepasste Betriebssysteme laufen.