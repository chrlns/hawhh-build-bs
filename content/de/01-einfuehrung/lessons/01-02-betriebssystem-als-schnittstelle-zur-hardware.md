---
title: Betriebssystem als Schnittstelle zur Hardware
chapter: 01-einfuehrung
lesson: 01-02-betriebssystem-als-schnittstelle-zur-hardware
order: 2
---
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

:::image{src="../media/rechner-schichten.svg" alt="Schichtenmodell: Anwendungsprogramme über dem Betriebssystem über der Hardware, Zugriff nur über Systemaufrufe" caption="Das Betriebssystem als vermittelnde Schicht zwischen Hardware und Anwendungen"}:::
Anwendungsprogramme müssen in der Lage sein die Hardware des Computersystems zu verwenden, andernfalls könnten sie gar nicht ausgeführt werden. Damit diese Anwendungsprogramme nicht aufwändig für die unterschiedlichste Hardware angepasst werden müssen, bietet das Betriebssystem standardisierte Schnittstellen für Anwendungsprogramme an.

Ein Beispiel: Ein Text-Editor will eine Datei laden und ruft daher die Systemfunktion `open` gefolgt von `read` auf. Die gewünschte Datei wird geöffnet und der Inhalt an den Text-Editor zurückgegeben.

Ohne die beiden Systemfunktionen müsste ein Text-Editor mindestens folgendes tun: anhand des Dateipfades den physischen Datenträger identifizieren (z. B. eine SSD), dann dem SSD-Controller mitteilen, dass der erste Block des Dateisystems gelesen werden soll, warten bis der Block geladen wurde, den Block nach dem Block des Verzeichnis, Unterverzeichnisses, etc. durchsuchen, herausfinden welche Datenblöcke zur Datei gehören, den SSD-Controller anweisen diese Blöcke zu lesen, usw.

Parallel müsste dafür gesorgt werden, dass der Mauszeiger sich bewegt während der ungeduldige User auf das Laden der Datei wartet, u.v.m.

Sie sehen: das Betriebssystem nimmt den Anwendungen eine ganze Menge nervige Arbeit ab! Es fungiert als eine Art „erweiterte Maschine“ (Tanenbaum 1995, S. 5), die den Computer für Anwendungen und Benutzer als eine abstrakte, leichter zu handhabende Einheit erscheinen lässt. Es verbirgt die Komplexität und Individualität der Hardwareschnittstellen hinter vereinfachten und vereinheitlichten Betriebssystemschnittstellen. Dadurch wird der Computer zu einer „Black Box“, deren interne Komplexität für den Benutzer und die Anwendungsprogramme weitgehend unsichtbar bleibt.

Anwendungsprogramme lassen sich somit auch vergleichsweise einfach von einem Betriebssystem auf ein anderes portieren, solange die Schnittstellen (weitestgehend) gleich bleiben. Das POSIX-API ist eine solche standardisierte Betriebssystem-Schnittstelle, die vor allem in Unix-ähnlichen Systemen verwendet wird. Sie definiert insbesondere Systemaufrufe und Shell-Funktionen.

:::quiz{src="01-02-betriebssystem-als-schnittstelle-zur-hardware.quiz.json"}:::
