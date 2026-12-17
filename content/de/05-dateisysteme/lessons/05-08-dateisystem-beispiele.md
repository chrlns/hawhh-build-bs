---
title: Beispiele für Dateisysteme
chapter: 05-dateisysteme
lesson: 05-08-dateisystem-beispiele
order: 8
---
Die Entwicklung von Dateisystemen hat im Laufe der Zeit zu verschiedenen Implementierungen geführt, die jeweils spezifische Vor- und Nachteile aufweisen. Zwei Beispiele, welche Grundlagen moderner Dateisysteme gelegt haben, sind das UNIX-V7-Dateisystem und das Linux ext2-Dateisystem.

### UNIX-V7-Dateisystem

Das UNIX-V7-Dateisystem, eingeführt im Jahr 1979, definierte grundlegende Prinzipien, die noch heute in vielen modernen Dateisystemen Anwendung finden. Es zeichnet sich durch folgende Hauptmerkmale aus:

- Byte-orientierte Dateien (Streams), die über I-Nodes verwaltet werden
- Partitionsstruktur mit Boot-Block, Superblock, I-Node-Tabelle und Datenblockbereich
- Verwendung von I-Nodes zur Speicherung von Dateiinformationen

Ein zentrales Konzept des UNIX-V7-Dateisystems ist die Verwendung von I-Nodes. Jeder I-Node enthält die Attribute einer Datei sowie Zeiger auf die zugehörigen Datenblöcke. Für kleine Dateien werden die ersten m Plattenblöcke (typischerweise 10 oder 12) direkt im I-Node referenziert. Bei größeren Dateien kommen indirekte Blöcke zum Einsatz, die auf weitere Zeigertabellen verweisen und somit die Verwaltung umfangreicherer Dateien ermöglichen.

*[in Arbeit]*

Eine bemerkenswerte Eigenschaft des UNIX-V7-Dateisystems ist die Möglichkeit, jede Partition (jedes Dateisystem) an beliebiger Stelle in der Verzeichnishierarchie einzuhängen („mount"). Dies ermöglicht eine flexible Organisation des Gesamtdateisystems über mehrere physische Datenträger hinweg.

Die Suche nach einer Datei, beispielsweise `/usr/ast/mbox`, erfolgt schrittweise durch Traversierung der Verzeichnisstruktur, wobei jeder Schritt einen I-Node-Zugriff und möglicherweise mehrere Datenblockzugriffe erfordert.

### Linux ext2-Dateisystem

Das Second Extended Filesystem (ext2) wurde als Nachfolger des Extended Filesystem (ext) für Linux entwickelt und stellte lange Zeit das Standarddateisystem für viele Linux-Distributionen dar. Es baut auf den Prinzipien des UNIX-V7-Dateisystems auf, führt aber Verbesserungen ein, um die Skalierbarkeit zu erhöhen und größere Dateisysteme und Dateien zu unterstützen.

Ext2 organisiert den Datenträger in Blockgruppen, was die Verwaltung großer Dateisysteme erleichtert und die Leistung verbessert, indem zusammengehörige Daten und Metadaten näher beieinander gespeichert werden.

*[in Arbeit]*

Jede Blockgruppe enthält eine Kopie des Superblocks und der Gruppendeskriptoren, gefolgt von dem Block-Bitmap, I-Node-Bitmap, I-Node-Tabelle und den Datenblöcken.

Ext2 erweitert das I-Node-Konzept, indem es zusätzliche Felder für erweiterte Attribute und Zugriffssteuerungslisten (ACLs) einführt. Dies ermöglicht eine feinere Kontrolle über Dateizugriffsrechte und unterstützt moderne Sicherheitsanforderungen.

Ein weiterer Vorteil von ext2 ist seine Robustheit gegenüber Systemabstürzen. Obwohl es kein Journaling implementiert (dies wurde erst mit dem Nachfolger ext3 eingeführt), bietet es Tools wie `e2fsck` zur Überprüfung und Reparatur des Dateisystems nach unerwarteten Systemausfällen.

### Zettabyte File System (ZFS)

*[in Arbeit]*
