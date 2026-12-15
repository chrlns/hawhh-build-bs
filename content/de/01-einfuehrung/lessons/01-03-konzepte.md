---
title: Betriebssystem-Konzepte
chapter: 01-einfuehrung
lesson: 01-03-konzepte
order: 3
---
Moderne Betriebssysteme basieren auf einer Reihe fundamentaler Konzepte, die sich im Laufe der Zeit entwickelt haben. Sie bilden die Grundlage für die komplexen Softwaresysteme, die wir heute verwenden. In diesem Abschnitt werden wir die wichtigsten Bestandteile eines Betriebssystems und ihre Funktionen näher betrachten.

### Bestandteile des Betriebssystems

Ein modernes Betriebssystem besteht aus mehreren Komponenten, die zusammenarbeiten, um die Hardware zu verwalten und eine Schnittstelle für Anwendungsprogramme bereitzustellen. Die Hauptkomponenten umfassen den Kernel, die Shell, Treiber und verschiedene Scheduler bzw. Manager.

Der **Kernel** bildet das Herzstück des Betriebssystems und operiert im privilegierten Kernelmodus mit direktem Zugriff auf die Hardware. Er ist verantwortlich für grundlegende Aufgaben wie Prozessverwaltung, Speicherverwaltung und die Koordination von Ein- und Ausgabeoperationen. Der Kernel stellt sicher, dass die verschiedenen Teile des Systems reibungslos zusammenarbeiten und die Ressourcen effizient genutzt werden.

:::info{title="Kernel-Modus und User-Modus"}
Das Umschalten zwischen Kernel-Modus und User-Modus ist Aufgabe des Kerns. Im Kernel-Modus hat der ausgeführte Code im Prinzip Vollzugriff auf die Hardware und kann alle Aspekte der Programmausführung und Speicherverwaltung beeinflussen. Es ist leicht verständlich, dass dieser Modus nicht für die Ausführung von Anwendungsprogrammen gedacht ist. Dafür ist der User-Mode gedacht.

Auf x86-CPUs (und auch auf anderen Architekturen) stehen unterschiedliche Schutzstufen von Ring 0 (am höchsten privilegiert) bis Ring 3 (am wenigsten privilegiert) zur Verfügung. Theoretisch könnte das Betriebssystem diese vier Stufen nutzen, um für die Prozesse unterschiedliche Schutzklassen zu definieren. Praktisch nutzen alle modernen Betriebssysteme nur Ring 0 (für den Kernel) und Ring 3 (für Anwendungsprogramme). Das Umschalten zwischen diesen Stufen kostet im Betrieb etwas Rechenaufwand.
:::

Die **Shell** dient als Benutzerschnittstelle und kann entweder grafisch (GUI) oder zeilenbasiert (Kommandozeileninterpreter, Konsole, siehe Abbildung fish-shell) sein. Sie nimmt Befehle des Benutzers entgegen, interpretiert diese und startet oder stoppt Prozesse entsprechend. Die Shell spielt eine entscheidende Rolle in der Interaktion zwischen Benutzer und System und bietet oft Werkzeuge zur Systemverwaltung und Automatisierung von Aufgaben.

:::image{src="images/fish-shell" alt="Eine textbasierte Shell" caption="Eine textbasierte Shell"}:::

**Treiber** sind spezielle Softwarekomponenten, die die Kommunikation zwischen dem Betriebssystem und spezifischer Hardware ermöglichen. Sie abstrahieren die Komplexität der Hardwareschnittstellen und stellen dem Betriebssystem eine einheitliche Schnittstelle zur Verfügung. Wenn der Hersteller der Hardware den Treiber bereitstellt, muss sich das Betriebssystem nicht um die einzelnen Details der spezifischen Hardware kümmern, sondern kann eine gemeinsame Schnittstelle verwenden, bspw. USB oder PCI.

**Scheduler** und verschiedene **Manager** sind für die effiziente Zuteilung und Verwaltung von Systemressourcen wie CPU-Zeit, Arbeitsspeicher und Ein-/Ausgabegeräten verantwortlich. Sie spielen eine entscheidende Rolle bei der Gewährleistung der Systemleistung und -stabilität.

### Prozesse und Prozessmanagement

Prozesse sind Einheiten der Ausführung in einem Betriebssystem. Ein *Prozess* ist im Wesentlichen ein in den Speicher geladenes, ausführbares Programm. Jeder Prozess hat seinen eigenen Adressraum und kann weitere Prozesse starten, was zu einer baumartigen Struktur von Prozessen führt.

Das *Prozessmanagement* ist eine der Hauptaufgaben des Betriebssystems. Es umfasst die Erstellung, Planung und Beendigung von Prozessen sowie die Zuweisung von Ressourcen. Prozesse können mit dem Kernel über Systemaufrufe kommunizieren und untereinander durch verschiedene Mechanismen der Interprozesskommunikation (IPC) interagieren.

Ein wichtiger Aspekt des Prozessmanagements ist das *Scheduling*, bei dem entschieden wird, welcher Prozess wann CPU-Zeit erhält. Moderne Betriebssysteme verwenden komplexe Scheduling-Algorithmen, um eine faire und effiziente Nutzung der CPU-Ressourcen zu gewährleisten.

### Dateisysteme

Dateisysteme sind ein zentrales Konzept in Betriebssystemen. Sie organisieren und verwalten Daten auf Speichermedien in Form von Dateien und Verzeichnissen. In Unix-ähnlichen Systemen wird das Konzept „Alles ist eine Datei“ verwendet, d. h. auch Hardware-Komponenten werden als Datei (Gerätedatei) dargestellt und können in vielen Fällen auch als solche gelesen und beschrieben werden.

Dateisysteme verwenden eine hierarchische Struktur, in der Dateien in Verzeichnissen organisiert sind. Jeder Prozess hat ein Arbeitsverzeichnis innerhalb des Verzeichnisbaums eines Dateisystems. Das Arbeitsverzeichnis kann durch Systemaufrufe geändert werden kann. Dateisysteme bieten Abstraktionen wie Dateien und Verzeichnisse, unabhängig von der zugrunde liegenden Hardware, und implementieren Zugriffskontrolle und Sicherheitsmechanismen.

Moderne Betriebssysteme unterstützen oft mehrere Dateisystemtypen, wobei viele Betriebssysteme ihr Standard-Dateisystem besitzen. Windows verwendet beispielsweise NTFS, Linux oft ext4 und FreeBSD setzt auf das moderne ZFS-Dateisystem. Viele Dateisysteme sind intern ähnlich aufgebaut und verwenden gleichartige Konzepte wie bspw. Journaling, bei dem Schreibzugriffe zunächst in einer Art Protokoll geschrieben werden, damit bei Stromausfällen die Integrität des Dateisystems schneller wiederhergestellt werden kann.

### Systemaufrufe

Systemaufrufe (Syscalls) sind die Schnittstelle zwischen Anwendungsprogrammen und dem Betriebssystem. Sie ermöglichen den kontrollierten Zugriff auf Systemressourcen und bilden eine kritische Sicherheitsgrenze zwischen Benutzer- und Kernelmodus.

Typische Systemaufrufe umfassen Operationen wie das Lesen und Schreiben von Dateien, das Erstellen und Beenden von Prozessen sowie die Verwaltung von Speicher. POSIX definiert eine standardisierte Schnittstelle für Systemaufrufe in Unix-ähnlichen Systemen, während Windows die Win32-API als Schnittstelle zu Systemfunktionen bereitstellt.

:::info{title="Systemaufrufe"}
Die Implementierung von Systemaufrufen variiert je nach Architektur. Beispielsweise werden auf x86-/amd64-CPUs Systemaufrufe oft durch spezielle Instruktionen wie `int 0x80` oder `syscall` ausgelöst. Diese Mechanismen ermöglichen den sicheren Übergang vom Benutzer- in den Kernelmodus, wo die eigentliche Systemfunktion ausgeführt wird.
:::