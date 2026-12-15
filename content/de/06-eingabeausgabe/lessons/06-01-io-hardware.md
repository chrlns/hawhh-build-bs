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

### Block Devices und Character Devices

*Block Devices* übertragen Daten immer blockweise, typischerweise in Größen von 512 bis 32768 Bytes. Ein wesentliches Merkmal ist der wahlfreie Zugriff auf diese Datenblöcke, da jeder Block direkt adressierbar ist. Festplatten und SSDs sind klassische Beispiele für Block Devices.

*Character Devices* hingegen senden oder empfangen einen kontinuierlichen Strom von Zeichen, wobei diese nicht einzeln adressierbar sind. Typische Vertreter sind Mäuse, Tastaturen und Netzwerkgeräte. Der Zugriff auf ein Character Device, beispielsweise das Lesen von einem Socket, erfolgt zeichenweise, wobei an vielen Stellen natürlich Puffer eingesetzt werden (können), die uns auch das Block-weise verarbeiten der Daten erlauben. Allerdings sind diese Blöcke nicht adressierbar und wir erhalten immer nur den nächsten Block.

Es ist wichtig zu beachten, dass diese Einteilung nicht immer eindeutig ist. Manche Geräte, wie USB-Speichersticks, können je nach Kontext sowohl als Block Device als auch als Character Device fungieren.

### Controller und ihre Funktionsweise

Controller sind essentielle Komponenten in der I/O-Architektur, die als Vermittler zwischen dem Hauptprozessor und den Ein-/Ausgabegeräten fungieren. Sie können auf dem Mainboard integriert, als separate Steckkarte oder direkt im Gerät selbst implementiert sein. Ihre Hauptaufgaben umfassen die Steuerung und Überwachung der angeschlossenen Geräte.

Ein typischer Controller verfügt über mindestens zwei Schnittstellen: eine zur Kommunikation mit dem Prozessor bzw. Hauptspeicher und eine zur Steuerung des spezifischen Gerätes. Zusätzlich besitzen Controller in der Regel einen internen Speicher (Puffer) und spezielle Register zur Steuerung und Statusüberwachung.

Die Kommunikation zwischen dem Betriebssystem und den Controllern erfolgt über verschiedene Mechanismen, die im folgenden Abschnitt näher erläutert werden.

### Zugriffstechniken

Für den Zugriff auf I/O-Geräte und deren Controller existieren verschiedene Techniken, die sich in ihrer Effizienz und Komplexität unterscheiden. Die drei Hauptmethoden sind der port-basierte Zugriff, Memory-Mapped I/O und Direct Memory Access (DMA).

#### Port-basierter Zugriff

Beim port-basierten Zugriff, auch als Programmed I/O bekannt, verwendet die CPU spezielle Befehle, um auf die Register des Controllers zuzugreifen. Diese Methode nutzt einen separaten I/O-Adressraum, der sich vom Hauptspeicher-Adressraum unterscheidet. Typische Befehle sind `in` zum Lesen und `out` zum Schreiben von Daten.

Ein Beispiel in x86-Assembler könnte wie folgt aussehen:

```
mov ecx, 4
loop: jz end
  in eax, 0x10  # Lese 32 Bit von Port 16 (0x10)
  mov [ebx], eax
  add ebx, 1
  sub ecx, 1
  jmp loop
end:
```

Dieser Code liest 12 Bytes (4 x 32 Bit) von einem I/O-Port. Der port-basierte Zugriff ist relativ einfach zu implementieren, benötigt aber viel Arbeit der CPU.

#### Memory-Mapped I/O

Bei Memory-Mapped I/O werden die Register und der Speicher des Controllers in den Adressraum des virtuellen Speichers eingeblendet. Dies ermöglicht den Zugriff auf I/O-Geräte mit denselben Befehlen, die auch für normale Speicherzugriffe verwendet werden. Der Vorteil liegt in der einheitlichen Behandlung von Speicher- und I/O-Operationen, was die Programmierung vereinfacht und potenziell die Leistung verbessert.
Gerade bei Geräten, die selbst über eigene Speicherbereiche verfügen, bspw. Grafikkarten mit ihrem Videospeicher, werden per MMIO angesprochen.

#### Direct Memory Access (DMA)

DMA ist eine fortgeschrittene Technik, die es ermöglicht, große Datenmengen direkt zwischen I/O-Geräten und dem Hauptspeicher zu übertragen, ohne die CPU für jeden Datentransfer zu beanspruchen. Bei dieser Methode übergibt das Betriebssystem dem DMA-Controller die Anfangsadresse und Größe des betreffenden Hauptspeicherbereichs. Der DMA-Controller steuert dann selbstständig den Datentransfer zwischen dem Gerätecontroller und dem Hauptspeicher.

Nach Abschluss der Operation informiert der DMA-Controller das Betriebssystem mittels eines Interrupts über das Ende des Transfers. DMA ist besonders effizient für die Übertragung großer Datenmengen, da es die CPU entlastet und parallele Verarbeitung ermöglicht.

Die Wahl der geeigneten Zugriffstechnik hängt von verschiedenen Faktoren ab, wie der Art des Gerätes, der benötigten Übertragungsgeschwindigkeit und der Systemarchitektur. Moderne Betriebssysteme implementieren oft eine Kombination dieser Techniken, um die Effizienz der I/O-Operationen zu optimieren und die Systemressourcen bestmöglich zu nutzen.