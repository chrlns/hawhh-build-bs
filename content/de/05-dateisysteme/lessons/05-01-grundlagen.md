---
title: Grundlagen
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
---
## Überblick

Dateisysteme stellen die Schnittstelle zwischen der abstrakten Konzeption von Daten in Anwendungsprogrammen und der physischen Speicherung auf Datenträgern dar. Sie ermöglichen die effiziente Organisation, Speicherung und den Zugriff auf Daten, wobei sie gleichzeitig die Komplexität der zugrunde liegenden Hardwarestrukturen vor dem Benutzer und den Anwendungen verbergen.

In diesem Kapitel werden wir die grundlegenden Konzepte und Implementierungstechniken von Dateisystemen eingehend untersuchen. Wir beginnen mit einer Betrachtung der elementaren Bausteine - Dateien und Verzeichnisse - und der Operationen, die auf ihnen ausgeführt werden können. Anschließend widmen wir uns den verschiedenen Methoden zur Organisation von Daten auf Speichermedien, einschließlich der Konzepte von zusammenhängender Belegung, verketteten Listen und indexbasierten Strukturen wie I-Nodes.

Ein besonderer Fokus liegt auf der Implementierung von (einfachen) Dateisystemen, an denen wir Grundprinzipien und Eigenschaften untersuchen, beispielsweise das Layout typischer Dateisysteme, die Bedeutung der Blockgröße und die Rolle des Master Boot Records und von Partitionen.

Zur Veranschaulichung der theoretischen Konzepte werden wir zwei konkrete Beispiele für Dateisysteme detailliert betrachten: das historisch bedeutsame UNIX-V7-Dateisystem und das etwas modernere (inzwischen aber auch alte) Linux ext2-Dateisystem. Diese Beispiele werden uns helfen, die praktische Umsetzung der diskutierten Prinzipien zu verstehen.

Abschließend befassen wir uns mit der Frage der Zuverlässigkeit von Dateisystemen. Wir untersuchen Methoden zur Konsistenzprüfung und -wiederherstellung, insbesondere das fsck-Tool, und diskutieren, wie Dateisysteme mit potenziellen Inkonsistenzen umgehen, die durch Systemabstürze oder Hardwarefehler entstehen können.

### Dateien und Verzeichnisse

Dateisysteme bilden die Grundlage für die persistente Speicherung von Daten in modernen Betriebssystemen. Sie organisieren Informationen in Form von Dateien, die als logische Einheiten von Daten betrachtet werden können. Dateien dienen sowohl als Datenquelle für Anwendungen als auch als langfristiger Speicher für Applikationsdaten. Um eine effiziente Verwaltung zu ermöglichen, werden Dateien in Verzeichnissen organisiert, die eine hierarchische Struktur bilden.

Ein Verzeichnis, auch als „Directory" oder Ordner bezeichnet, erfüllt mehrere wichtige Funktionen. Es stellt eine Abbildung zwischen Dateinamen und den entsprechenden Dateien her und enthält eine Liste aller Dateinamen sowie zugehörige Verwaltungsinformationen. Zu diesen Informationen gehören typischerweise Attribute Größe, Speicherdatum, Status, eventuell Dateityp sowie Besitz- und Zugriffsrechte. Verzeichnisse selbst sind ebenfalls spezielle Dateien, die in den meisten Dateisystemen Teil einer hierarchischen Baumstruktur sind.

Die Benennung von Dateien folgt in der Regel einem Schema, bei dem ein Dateiname aus einem Namen und einer Endung besteht, wobei dies nicht zwingend erforderlich ist. Zur genaueren Identifizierung des Dateityps werden häufig MIME-Types verwendet. Dateien können verschiedene Typen aufweisen, wobei die grundlegendste Form ein Strom von Bytes ist.

In UNIX-Betriebssystemen sind spezielle Gerätedateien auch eine verbreitete Form, um Hardware im Benutzermodus verfügbar zu machen, beispielsweise sind Datenträger wie Festplatten auch als *eine* Datei zugreifbar. In Kapitel [Input/Output](../../pages/06-eingabeausgabe/06-01-io-hardware.html) wird näher auf diesen Aspekt eingegangen.

### Dateioperationen und Verzeichnisoperationen

Betriebssysteme stellen eine Reihe von Operationen zur Verfügung, um mit Dateien und Verzeichnissen zu interagieren.
Zu den grundlegenden Dateioperationen gehören das Erstellen (`create`), Löschen (`remove`), Öffnen (`open`), Schließen (`close`), Lesen (`read`), Schreiben (`write`), Anhängen (`append`) und das Setzen der Lese-/Schreibposition (`seek`). Darüber hinaus können Attribute gelesen und gesetzt, Dateien umbenannt und symbolische oder direkte Verweise (Links) erstellt werden. Diese Operationen stehen typischerweise als Systemaufrufe zur Verfügung.

POSIX-kompatible Systeme bieten standardisierte Funktionen wie `open()`, `close()`, `read()`, `write()` und `fcntl()` an. Diese Funktionen arbeiten typischerweise synchron (blockierend), können aber in erweiterten Implementierungen auch asynchron ausgeführt werden.
Eine besondere Form des Dateizugriffs stellen Memory Mapped Files dar, bei denen Dateien direkt in den virtuellen Speicher eingeblendet werden, was einen parallelen und wahlfreien Zugriff mehrerer Prozesse ermöglicht. Zudem können auf diese Weise sehr große Dateien geöffnet und bearbeitet werden, die ansonsten nicht in den Arbeitsspeicher passen würden.

Verzeichnisoperationen umfassen das Erstellen (`mkdir`), Löschen (`rmdir`), Öffnen (`opendir`), Schließen (`closedir`) und Lesen (`readdir`) von Verzeichnissen. Diese speziellen Operationen ergänzen die allgemeinen Dateioperationen, da Verzeichnisse letztlich auch als spezielle Dateien betrachtet werden können.

### Datenträger und Blockkonzept

Dateisysteme werden auf physischen Datenträgern wie Festplatten, SSDs, USB-Sticks oder Speicherkarten implementiert. Diese Datenträger stellen in der Regel einen linearen Speicherbereich zur Verfügung, der in Blöcke unterteilt ist. Ein Block (manchmal auch Sektor genannt) ist die kleinste adressierbare Einheit und hat typischerweise eine Größe von 512 Bytes oder 4 Kilobytes. Die Adressierung erfolgt linear über Blocknummern.

Dateisysteme verwenden als kleinste Organisationseinheit häufig auch Blöcke, die einem oder einem Vielfachen eines physischen Blockes auf dem Datenträger entsprechen. Diese Blöcke werden auch als *logische* Blöcke bezeichnet.
Die Wahl der logischen Blockgröße ist ein wichtiger Aspekt bei der Implementierung eines Dateisystems. Eine zu große Blockgröße kann zu Platzverschwendung bei kleinen Dateien führen, während eine zu kleine Blockgröße einen hohen Verwaltungsaufwand insbesondere bei großen Dateien verursacht. Typische Blockgrößen reichen von 1 KiB (klassisches UNIX) bis zu 64 KiB (MS-DOS/Windows), wobei 4 KiB eine häufig verwendete Standardgröße darstellt.

Um Dateien effizient auf den Datenträgern zu organisieren, verwenden Dateisysteme verschiedene Belegungsmethoden. Dazu gehören die zusammenhängende Belegung, die Belegung mittels verketteter Liste und die Verwendung von Datei-Allokationstabellen (FAT) oder I-Nodes. Diese Methoden ermöglichen es dem Betriebssystem, die logische Struktur von Dateien und Verzeichnissen auf die physische Struktur der Datenträgerblöcke abzubilden.

Die Implementierung eines Dateisystems umfasst auch spezielle Strukturen wie den Master Boot Record (MBR), Partitionen und den Superblock. Der MBR enthält wichtige Informationen zum Booten des Systems und zur Partitionierung des Datenträgers. Jede Partition kann ein eigenes Dateisystem beherbergen, was Flexibilität in der Datenorganisation ermöglicht. Der Superblock eines Dateisystems enthält kritische Informationen über dessen Struktur und Eigenschaften. Häufig speichern Dateisysteme Kopien des Superblocks an verschiedenen Stellen des Dateisystems, um das Dateisystem bei Hardware-Defekten wie Oberflächenfehlern von Festplatten wieder rekonstruieren zu können.