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

Ein Betriebssystem ist eine komplexe Software, die als Schnittstelle zwischen der Hardware eines Computers und den Anwendungsprogrammen fungiert (Tanenbaum/Woodhull 2006, S. 4 ff.; Tanenbaum 1995, S. 5 ff.). Die Komplexität ist keine notwendige Bedingung für ein Betriebssystem, sondern ergibt sich aus den zentralen Aufgaben, die es erfüllen muss:

- Initialisierung und Verwaltung bzw. Organisation der Hardwareressourcen
- Bereitstellung einer einheitlichen Schnittstelle für Anwendungsprogramme
- Koordination von gleichzeitig ablaufenden Prozessen (Anwendungen)
- Gewährleistung der Systemsicherheit und des Datenschutzes

Das Betriebssystem bildet somit die grundlegende Softwareschicht, die den Betrieb eines Computers ermöglicht und die Ausführung von Anwendungen und Aufgaben steuert.

:::quiz{src="01-01-was-ist-ein-betriebssystem.quiz.json"}:::
