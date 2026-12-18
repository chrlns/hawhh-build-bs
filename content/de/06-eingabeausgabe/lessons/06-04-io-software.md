---
title: Grundlagen der I/O-Software
chapter: 06-eingabeausgabe
lesson: 06-04-io-software
order: 4
---
Die Ein- und Ausgabesoftware bildet eine Schnittstelle zwischen der Hardware und den Anwendungsprogrammen in einem Betriebssystem. Sie abstrahiert die Komplexität der zugrunde liegenden Hardware und bietet eine einheitliche Schnittstelle für Anwendungsprogramme, während sie gleichzeitig die effiziente Nutzung der Ressourcen gewährleistet.

### Ziele und Schichten der Ein-/Ausgabesoftware

Die primären Ziele der Ein-/Ausgabesoftware umfassen:

- Bereitstellung einer einheitlichen Schnittstelle zur Hardware, um die Programmierung zu vereinfachen
- Effiziente Verwaltung der Ressourcen und Ermöglichung paralleler Zugriffe
- Gewährleistung von Sicherheitsaspekten
- Optimierung der Geräteauslastung bei gleichzeitiger Minimierung der Belastung zentraler Ressourcen wie CPU und Speicher

Die Ein-/Ausgabesoftware ist in mehrere Schichten unterteilt, wobei jede Schicht spezifische Aufgaben erfüllt und auf den darunterliegenden Schichten aufbaut. Eine typische Schichtenarchitektur könnte wie folgt aussehen:

Von unten nach oben:
1. Hardware-Ebene (physische Geräte und Controller)
2. Interrupt-Handler
3. Gerätetreiber
4. Geräteunabhängige I/O-Software
5. Benutzerprozesse und Anwendungen

:::image{src="../media/io-schichten.svg" alt="Schichtenmodell der E/A-Software: Anwendung, geräteunabhängige Schicht, Gerätetreiber, Controller, physisches Gerät" caption="Die Schichten der Ein-/Ausgabesoftware von oben nach unten"}:::

### Interrupts und ihre Behandlung

Interrupts sind asynchrone Unterbrechungen des normalen CPU-Programmablaufs und spielen eine zentrale Rolle in der effizienten Verwaltung von I/O-Operationen. Der Ablauf einer Interruptbehandlung umfasst typischerweise folgende Schritte:

1. Ein Gerät signalisiert einen Interrupt über den Programmable Interrupt Controller (PIC).
2. Die CPU unterbricht ihre aktuelle Ausführung und sichert ihren Zustand.
3. Der entsprechende Interrupt-Handler wird ausgeführt.
4. Nach Abschluss der Behandlung wird der CPU-Zustand wiederhergestellt.
5. Die normale Ausführung wird fortgesetzt.

Interrupts ermöglichen es dem Betriebssystem, rasch auf Ereignisse zu reagieren, ohne ständig den Status von Geräten abfragen zu müssen (Polling).

### Gerätetreiber

Gerätetreiber sind spezielle Softwarekomponenten, die als Schnittstelle zwischen dem Betriebssystem und spezifischen Hardware-Geräten fungieren. Sie haben folgende Hauptaufgaben:

- Initialisierung des E/A-Geräts beim Systemstart
- Vorbereitung und Aktivierung von E/A-Operationen
- Reaktion auf Geräte-Interrupts
- Fehlerbehandlung

Gerätetreiber können als eigene Prozesse oder als Betriebssystem-interne Funktionen implementiert werden. Ihre Einbindung in das Betriebssystem kann durch Integration in den Kernel, Laden bei Systemstart oder dynamisches Laden zur Laufzeit erfolgen.

In Linux sind Gerätetreiber häufig als Kernel-Module implementiert. Ein solches Modul kann mit den Befehlen `insmod` oder `modprobe` in den laufenden Kernel geladen werden.

### UNIX E/A-Konzept

Das UNIX E/A-Konzept ist vergleichsweise Einfachheit und Konsistenz. Wesentliche Merkmale sind:

- Integration aller Geräte in das Dateisystem als *special files* (im Verzeichnis `/dev/`)
- Verwendung von Standardfunktionen wie `open()`, `close()`, `read()`, `write()` für den Gerätezugriff
- Zusätzliche `ioctl()`-Funktion für gerätespezifische Operationen
- Zugriff über spezielle I-Nodes mit Major und Minor Device Numbers zur Identifikation von Gerätetyp und -instanz

:::quiz{src="06-04-io-software.quiz.json"}:::
