---
title: Grundlagen der I/O-Hardware
chapter: 06-eingabeausgabe
lesson: 06-01-io-hardware
order: 1
---
## Überblick

Ein- und Ausgabeoperationen stellen die Schnittstelle zwischen der abstrakten Welt der Softwareanwendungen und der physischen Realität der Hardwarekomponenten. Dieses Kapitel widmet sich der komplexen Interaktion zwischen Betriebssystem, Anwendungssoftware und den vielfältigen Ein- und Ausgabegeräten eines Computersystems.

Wir beginnen mit einer Betrachtung der grundlegenden I/O-Hardware. Hierbei unterscheiden wir zwischen insbesondere zwischen blockorientierten und zeichenorientierten Geräten, und untersuchen die Rolle von Controllern als Vermittler zwischen Betriebssystem und Peripheriegeräten. Besondere Aufmerksamkeit wird den verschiedenen Zugriffstechniken gewidmet, einschließlich des port-basierten Zugriffs, des Memory-Mapped I/O und des Direct Memory Access (DMA).

Im Anschluss wenden wir uns den softwareseitigen Aspekten der Ein- und Ausgabeverwaltung zu. Wir analysieren die Ziele und die Schichtenarchitektur der I/O-Software und betrachten verschiedene Implementierungsstrategien wie die programmierte Ein-/Ausgabe und die Interrupt-gesteuerte Ein-/Ausgabe. Die zentrale Rolle von Gerätetreibern und das UNIX E/A-Konzept werden ebenfalls eingehend erörtert.

Dann schauen wir uns noch ein paar Hardware-Komponenten an, die für die Ein- und Ausgabe von besonderer Bedeutung sind. Dazu gehören Festspeicher, sowohl in Form mechanischer Festplatten als auch moderner Solid-State-Drives, sowie Uhren und Timer, die für die zeitbasierte Steuerung des Betriebssystems unerlässlich sind. Im Bereich der Ausgabegeräte betrachten wir sowohl die traditionelle Textmodus-Ausgabe als auch moderne grafische Benutzeroberflächen und die komplexe Architektur moderner Grafikkarten.

Abschließend widmen wir uns den Herausforderungen des I/O-Schedulings und den Optimierungsstrategien, die moderne Betriebssysteme einsetzen, um eine effiziente und faire Nutzung der Ein- und Ausgaberessourcen zu gewährleisten.

Die Ein- und Ausgabe (I/O) ist ein elementarer Bestandteil jedes Computersystems und ermöglicht die Interaktion zwischen dem Rechner und seiner Umgebung. Das Betriebssystem spielt dabei eine zentrale Rolle als Verwalter der Hardware, indem es diese initialisiert, Zugriffe steuert und für eine sichere sowie faire Verteilung der Ressourcen sorgt.

### Ein- und Ausgabegeräte

Ein- und Ausgabegeräte lassen sich aus Sicht der Programmierung in verschiedene Klassen einteilen. Zu den Eingabegeräten zählen beispielsweise Peripheriegeräte wie Tastaturen, Mäuse und Sensoren, während Bildschirme, Drucker und Roboterarme typische Ausgabegeräte darstellen (okay, Roboterarme sind vielleicht noch nicht so typisch). Speichergeräte wie Festplatten oder DVDs können sowohl für Ein- als auch Ausgabe verwendet werden. Eine grobe Einteilung unterscheidet zwischen blockorientierten Geräten (Block Devices) und zeichenorientierten Geräten (Character Devices), wobei es auch Geräte gibt, die sich nicht eindeutig zuordnen lassen.

:::quiz{src="06-01-io-hardware.quiz.json"}:::
