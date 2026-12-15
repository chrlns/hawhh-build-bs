---
title: Prozesse und Prozessmanagement
chapter: 01-einfuehrung
lesson: 01-08-prozesse-und-prozessmanagement
order: 8
---
### Prozesse und Prozessmanagement

Prozesse sind Einheiten der Ausführung in einem Betriebssystem. Ein *Prozess* ist im Wesentlichen ein in den Speicher geladenes, ausführbares Programm. Jeder Prozess hat seinen eigenen Adressraum und kann weitere Prozesse starten, was zu einer baumartigen Struktur von Prozessen führt.

Das *Prozessmanagement* ist eine der Hauptaufgaben des Betriebssystems. Es umfasst die Erstellung, Planung und Beendigung von Prozessen sowie die Zuweisung von Ressourcen. Prozesse können mit dem Kernel über Systemaufrufe kommunizieren und untereinander durch verschiedene Mechanismen der Interprozesskommunikation (IPC) interagieren.

Ein wichtiger Aspekt des Prozessmanagements ist das *Scheduling*, bei dem entschieden wird, welcher Prozess wann CPU-Zeit erhält. Moderne Betriebssysteme verwenden komplexe Scheduling-Algorithmen, um eine faire und effiziente Nutzung der CPU-Ressourcen zu gewährleisten.

### Dateisysteme

Dateisysteme sind ein zentrales Konzept in Betriebssystemen. Sie organisieren und verwalten Daten auf Speichermedien in Form von Dateien und Verzeichnissen. In Unix-ähnlichen Systemen wird das Konzept „Alles ist eine Datei“ verwendet, d. h. auch Hardware-Komponenten werden als Datei (Gerätedatei) dargestellt und können in vielen Fällen auch als solche gelesen und beschrieben werden.

Dateisysteme verwenden eine hierarchische Struktur, in der Dateien in Verzeichnissen organisiert sind. Jeder Prozess hat ein Arbeitsverzeichnis innerhalb des Verzeichnisbaums eines Dateisystems. Das Arbeitsverzeichnis kann durch Systemaufrufe geändert werden. Dateisysteme bieten Abstraktionen wie Dateien und Verzeichnisse, unabhängig von der zugrunde liegenden Hardware, und implementieren Zugriffskontrolle und Sicherheitsmechanismen.

Moderne Betriebssysteme unterstützen oft mehrere Dateisystemtypen, wobei viele Betriebssysteme ihr Standard-Dateisystem besitzen. Windows verwendet beispielsweise NTFS, Linux oft ext4 und FreeBSD setzt auf das moderne ZFS-Dateisystem. Viele Dateisysteme sind intern ähnlich aufgebaut und verwenden gleichartige Konzepte wie bspw. Journaling, bei dem Schreibzugriffe zunächst in einer Art Protokoll geschrieben werden, damit bei Stromausfällen die Integrität des Dateisystems schneller wiederhergestellt werden kann.

### Systemaufrufe

Systemaufrufe (Syscalls) sind die Schnittstelle zwischen Anwendungsprogrammen und dem Betriebssystem. Sie ermöglichen den kontrollierten Zugriff auf Systemressourcen und bilden eine kritische Sicherheitsgrenze zwischen Benutzer- und Kernelmodus.

Typische Systemaufrufe umfassen Operationen wie das Lesen und Schreiben von Dateien, das Erstellen und Beenden von Prozessen sowie die Verwaltung von Speicher. POSIX definiert eine standardisierte Schnittstelle für Systemaufrufe in Unix-ähnlichen Systemen, während Windows die Win32-API als Schnittstelle zu Systemfunktionen bereitstellt.

:::info{title="Systemaufrufe"}
Die Implementierung von Systemaufrufen variiert je nach Architektur. Beispielsweise werden auf x86-/amd64-CPUs Systemaufrufe oft durch spezielle Instruktionen wie `int 0x80` oder `syscall` ausgelöst. Diese Mechanismen ermöglichen den sicheren Übergang vom Benutzer- in den Kernelmodus, wo die eigentliche Systemfunktion ausgeführt wird.
:::

:::quiz{src="01-08-prozesse-und-prozessmanagement.quiz.json"}:::
