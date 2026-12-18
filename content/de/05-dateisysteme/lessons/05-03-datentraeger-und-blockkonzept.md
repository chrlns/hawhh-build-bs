---
title: Datenträger und Blockkonzept
chapter: 05-dateisysteme
lesson: 05-03-datentraeger-und-blockkonzept
order: 3
---
### Datenträger und Blockkonzept

Dateisysteme werden auf physischen Datenträgern wie Festplatten, SSDs, USB-Sticks oder Speicherkarten implementiert. Diese Datenträger stellen in der Regel einen linearen Speicherbereich zur Verfügung, der in Blöcke unterteilt ist. Ein Block (manchmal auch Sektor genannt) ist die kleinste adressierbare Einheit und hat typischerweise eine Größe von 512 Bytes oder 4 Kilobytes. Die Adressierung erfolgt linear über Blocknummern.

Dateisysteme verwenden als kleinste Organisationseinheit häufig auch Blöcke, die einem oder einem Vielfachen eines physischen Blockes auf dem Datenträger entsprechen. Diese Blöcke werden auch als *logische* Blöcke bezeichnet.

Die Wahl der logischen Blockgröße ist ein wichtiger Aspekt bei der Implementierung eines Dateisystems. Eine zu große Blockgröße kann zu Platzverschwendung bei kleinen Dateien führen, während eine zu kleine Blockgröße einen hohen Verwaltungsaufwand insbesondere bei großen Dateien verursacht. Typische Blockgrößen reichen von 1 KiB (klassisches UNIX) bis zu 64 KiB (MS-DOS/Windows), wobei 4 KiB eine häufig verwendete Standardgröße darstellt.

Um Dateien effizient auf den Datenträgern zu organisieren, verwenden Dateisysteme verschiedene Belegungsmethoden. Dazu gehören die zusammenhängende Belegung, die Belegung mittels verketteter Liste und die Verwendung von Datei-Allokationstabellen (FAT) oder I-Nodes. Diese Methoden ermöglichen es dem Betriebssystem, die logische Struktur von Dateien und Verzeichnissen auf die physische Struktur der Datenträgerblöcke abzubilden.

Die Implementierung eines Dateisystems umfasst auch spezielle Strukturen wie den Master Boot Record (MBR), Partitionen und den Superblock. Der MBR enthält wichtige Informationen zum Booten des Systems und zur Partitionierung des Datenträgers. Jede Partition kann ein eigenes Dateisystem beherbergen, was Flexibilität in der Datenorganisation ermöglicht. Der Superblock eines Dateisystems enthält kritische Informationen über dessen Struktur und Eigenschaften. Häufig speichern Dateisysteme Kopien des Superblocks an verschiedenen Stellen des Dateisystems, um das Dateisystem bei Hardware-Defekten wie Oberflächenfehlern von Festplatten wieder rekonstruieren zu können.

:::quiz{src="05-03-datentraeger-und-blockkonzept.quiz.json"}:::
