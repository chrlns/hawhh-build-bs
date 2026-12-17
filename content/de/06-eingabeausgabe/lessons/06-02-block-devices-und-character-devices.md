---
title: Block Devices und Character Devices
chapter: 06-eingabeausgabe
lesson: 06-02-block-devices-und-character-devices
order: 2
---
### Block Devices und Character Devices

*Block Devices* übertragen Daten immer blockweise, typischerweise in Größen von 512 bis 32768 Bytes. Ein wesentliches Merkmal ist der wahlfreie Zugriff auf diese Datenblöcke, da jeder Block direkt adressierbar ist. Festplatten und SSDs sind klassische Beispiele für Block Devices.

*Character Devices* hingegen senden oder empfangen einen kontinuierlichen Strom von Zeichen, wobei diese nicht einzeln adressierbar sind. Typische Vertreter sind Mäuse, Tastaturen und Netzwerkgeräte. Der Zugriff auf ein Character Device, beispielsweise das Lesen von einem Socket, erfolgt zeichenweise, wobei an vielen Stellen natürlich Puffer eingesetzt werden (können), die uns auch das Block-weise verarbeiten der Daten erlauben. Allerdings sind diese Blöcke nicht adressierbar und wir erhalten immer nur den nächsten Block.

Es ist wichtig zu beachten, dass diese Einteilung nicht immer eindeutig ist. Manche Geräte, wie USB-Speichersticks, können je nach Kontext sowohl als Block Device als auch als Character Device fungieren.

### Controller und ihre Funktionsweise

Controller sind essentielle Komponenten in der I/O-Architektur, die als Vermittler zwischen dem Hauptprozessor und den Ein-/Ausgabegeräten fungieren. Sie können auf dem Mainboard integriert, als separate Steckkarte oder direkt im Gerät selbst implementiert sein. Ihre Hauptaufgaben umfassen die Steuerung und Überwachung der angeschlossenen Geräte.

Ein typischer Controller verfügt über mindestens zwei Schnittstellen: eine zur Kommunikation mit dem Prozessor bzw. Hauptspeicher und eine zur Steuerung des spezifischen Gerätes. Zusätzlich besitzen Controller in der Regel einen internen Speicher (Puffer) und spezielle Register zur Steuerung und Statusüberwachung.

Die Kommunikation zwischen dem Betriebssystem und den Controllern erfolgt über verschiedene Mechanismen, die im folgenden Abschnitt näher erläutert werden.

:::quiz{src="06-02-block-devices-und-character-devices.quiz.json"}:::
