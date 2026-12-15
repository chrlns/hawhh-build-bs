---
title: Was ist ein Betriebssystem?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
---
## Überblick

Betriebssysteme bilden das Fundament moderner Computersysteme und spielen damit eine zentrale Rolle in der Informationstechnologie. Sie fungieren als oft unsichtbare Vermittler, als Schnittstelle zwischen der Hardware eines Computers und den Anwendungsprogrammen, die darauf ausgeführt werden. In diesem einführenden Kapitel werden wir die grundlegenden Konzepte, Funktionen und Strukturen von Betriebssystemen, insbesondere der Betriebssystem-Kerne (Kernel), erkunden.

Wir beginnen mit einer Betrachtung der Frage *Was ist ein Betriebssystem?*, um ein Verständnis für die Aufgaben und die Bedeutung dieser komplexen Software zu entwickeln. Anschließend werfen wir einen Blick auf die durchaus faszinierende Geschichte der Betriebssysteme, die eng mit der Entwicklung der Computertechnologie verknüpft ist.

Wir werden auch verschiedene Strukturen (oder Architekturen) von Betriebssystem-Kernen kennenlernen, von monolithischen Systemen bis hin zu Mikrokernen.

Abschließend werden wir uns in diesem Kapitel mit den Grundlagen von Linux befassen, einem der wichtigsten und weitverbreitetsten Betriebssystem-Kerne der Gegenwart. Dies wird nicht nur unser Verständnis für die praktische Anwendung von Betriebssystemkonzepten vertiefen, sondern auch eine Grundlage für die Praktikumsaufgaben schaffen.

Im weiteren Verlauf dieses Dokuments werden wir uns mit den grundlegenden Konzepten auseinandersetzen, die allen modernen Betriebssystemen zugrunde liegen. Dazu gehören Themen wie Prozessverwaltung, Speichermanagement, Dateisysteme, Sicherheitsaspekte und Virtualisierung.

:::info{title="Hinweise zur Implementierung von Betriebssystemen"}
Dieses Dokument ist kein Implementierungsleitfaden für ein neues Betriebssystem. Dennoch ist es sicherlich interessant bei Betriebssystemen unter die Haube zu schauen. Wir werden dies im Verlauf des Dokuments im wortwörtlichen Rahmen dieser Textkästen tun, wenn es thematisch passend ist.
:::

:::try{title="Hinweise zur Anwendung"}
Im Verlauf des Dokuments gibt es an der einen oder anderen Stelle praktische Dinge, die man direkt ausprobieren kann. Dies stelle ich in diesen Textkästen dar.

Wenn Shell-Kommandos angegeben werden, achten Sie auf das erste Zeichen:
`# Dies ist ein Befehl, der root-Rechte erfordert` und
`$ dies ist ein Befehl, der nur normale Benutzerrechte erfordert`.
:::

Vermutlich hat jede Person, die ein nicht triviales technisches Gerät verwendet hat, schon einmal Kontakt mit einem Betriebssystem gehabt und möglicherweise auch eine gewisse Vorstellung davon. Grund genug uns einmal eine Definition und die Aufgabenbereiche von Betriebssystemen genauer anzuschauen.

### Definition und Aufgaben

Ein Betriebssystem ist eine komplexe Software, die als Schnittstelle zwischen der Hardware eines Computers und den Anwendungsprogrammen fungiert (Tanenbaum/Woodhull 2006, S. 4 ff.; Tanenbaum 1995, S. 5 ff.). Die Komplexität ist keine notwendige Bedingung für ein Betriebssystem, sondern ergibt sich aus den zentrale Aufgaben, die es erfüllen muss:

- Initialisierung und Verwaltung bzw. Organisation der Hardwareressourcen
- Bereitstellung einer einheitlichen Schnittstelle für Anwendungsprogramme
- Koordination von gleichzeitig ablaufenden Prozessen (Anwendungen)
- Gewährleistung der Systemsicherheit und des Datenschutzes

Das Betriebssystem bildet somit die grundlegende Softwareschicht, die den Betrieb eines Computers ermöglicht und die Ausführung von Anwendungen und Aufgaben steuert.

### Betriebssystem als Schnittstelle zur Hardware

Das Betriebssystem fungiert als vermittelnde Schicht zwischen der physischen Hardware und der Anwendungssoftware. Es erfüllt dabei folgende Funktionen:

- Abstraktion der komplexen Hardwaredetails
- Bereitstellung einer standardisierten Programmierschnittstelle (API) für Anwendungen
- Verwaltung des Zugriffs auf Hardwareressourcen
- Koordination konkurrierender Anforderungen verschiedener Anwendungen
- Vereinfachung der Hardwarenutzung für Anwendungsprogramme
- Bereitstellung einer einheitlichen Schnittstelle für verschiedene Hardwarekomponenten
- Ermöglichung der Portabilität von Software zwischen verschiedenen Hardwareplattformen

In der Struktur eines Rechnersystems liegt das Betriebssystem zwischen der Hardware (einschließlich BIOS/Firmware) und den Anwendungsprogrammen. Es bildet somit eine essentielle Zwischenschicht, die die Komplexität der darunterliegenden Hardware vor den Anwendungen und Benutzern verbirgt.
Anwendungsprogramme müssen in der Lage sein die Hardware des Computersystems zu verwenden, andernfalls könnten sie gar nicht ausgeführt werden. Damit diese Anwendungsprogramme nicht aufwändig für die unterschiedlichste Hardware angepasst werden müssen, bietet das Betriebssysteme standardisierte Schnittstellen für Anwendungsprogramme an.

Ein Beispiel: Ein Text-Editor will eine Datei laden und ruft daher die Systemfunktion `open` gefolgt von `read` auf. Die gewünschte Datei wird geöffnet und der Inhalt an den Text-Editor zurückgegeben.
Ohne die beiden Systemfunktionen müsste ein Text-Editor mindestens folgendes tun: anhand des Dateipfades den physischen Datenträger identifizieren (z. B. eine SSD), dann dem SSD-Controller mitteilen, dass er erste Block des Dateisystem gelesen werden soll, warten bis der Block geladen wurde, den Block nach dem Block des Verzeichnis, Unterverzeichnisses, etc. durchsuchen, herausfinden welche Datenblöcke zur Datei gehören, den SSD-Controller anweisen diese Blöcke zu lesen, usw.
Parallel müsste dafür gesorgt werden, dass der Mauszeiger sich bewegt während der ungeduldige User auf das Laden der Datei wartet, u.v.m.

Sie sehen: das Betriebssystem nimmt den Anwendungen eine ganze Menge nervige Arbeit ab! Es fungiert als eine Art „erweiterte Maschine“ (Tanenbaum 1995, S. 5), die den Computer für Anwendungen und Benutzer als eine abstrakte, leichter zu handhabende Einheit erscheinen lässt. Es verbirgt die Komplexität und Individualität der Hardwareschnittstellen hinter vereinfachten und vereinheitlichten Betriebssystemschnittstellen. Dadurch wird der Computer zu einer „Black Box“, deren interne Komplexität für den Benutzer und die Anwendungsprogramme weitgehend unsichtbar bleibt.

Anwendungsprogramme lassen sich somit auch vergleichsweise einfach von einem Betriebssystem auf ein anderes portieren, solange die Schnittstellen (weitestgehend) gleich bleiben. Das POSIX-API ist eine solche standardisierte Betriebssystem-Schnittstelle, die vor allem in Unix-ähnlichen Systemen verwendet wird. Sie definiert insbesondere Systemaufrufe und Shell-Funktionen.

### Ressourcenverwaltung

Ein weiterer zentraler Aspekt eines Betriebssystems ist die effiziente Verwaltung der verfügbaren Hardwareressourcen (Betriebsmittel) (Tanenbaum 1995, S. 7). Dies umfasst:

- CPU-Zeitplanung (Scheduling)
- Speicherverwaltung (Arbeitsspeicher und Festspeicher)
- Verwaltung von Ein- und Ausgabegeräten (allgemein: Hardware)
- Koordination konkurrierender Prozesse und Threads

Das Betriebssystem muss sicherstellen, dass die begrenzten Ressourcen des Computersystems effizient genutzt werden. Es entscheidet, welches Programm wann auf welche Ressourcen zugreifen darf, und sorgt für eine faire Verteilung der Ressourcen unter den laufenden Programmen.

Ein anschauliches Beispiel für die Ressourcenverwaltung ist die Ausführung mehrerer Programme gleichzeitig. Das Betriebssystem muss entscheiden, wie die CPU-Zeit zwischen den Programmen aufgeteilt wird, wie der verfügbare Arbeitsspeicher zugewiesen wird und wie Konflikte bei gleichzeitigen Zugriffen auf Hardwarekomponenten gelöst werden.

Durch diese umfassende Ressourcenverwaltung ermöglicht das Betriebssystem den effizienten und parallelen Betrieb mehrerer Programme auf einem einzelnen Computersystem, was die Grundlage für moderne Multitasking-Systeme bildet (Silberschatz et al. 2018). Die Weiterentwicklung der Betriebssysteme erfolgte daher aus der simplen Notwendigkeit heraus, weil anders die komplexer werdende Hardware nicht sinnvoll verwendet werden konnte. Ein Grund sich die Geschichte der Betriebssysteme einmal kurz anzuschauen.