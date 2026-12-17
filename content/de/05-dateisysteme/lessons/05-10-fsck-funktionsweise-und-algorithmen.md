---
title: fsck - Funktionsweise und Algorithmen
chapter: 05-dateisysteme
lesson: 05-10-fsck-funktionsweise-und-algorithmen
order: 10
---
### fsck - Funktionsweise und Algorithmen

Das Unix-Tool „fsck“ (File System Consistency Check) ist ein besonders ausgereiftes Beispiel für ein Konsistenzprüfungswerkzeug. Seine Funktionsweise lässt sich in mehrere Phasen unterteilen:

1. Superblock-Prüfung: Zunächst wird der Superblock auf Gültigkeit und Konsistenz überprüft. Bei schwerwiegenden Fehlern kann fsck auf eine Backup-Kopie des Superblocks zurückgreifen.

2. Freie Blöcke und I-Nodes: fsck erstellt zwei separate Tabellen - eine für benutzte Blöcke basierend auf den I-Node-Informationen und eine für freie Blöcke anhand der aktuellen Freiliste. Jeder Block sollte genau einmal in einer der beiden Tabellen vorkommen.

3. Verzeichnisstruktur: Die Verzeichnishierarchie wird traversiert, um sicherzustellen, dass alle Verzeichniseinträge gültig sind und auf existierende I-Nodes verweisen.

4. Linkzähler: Die Anzahl der Hardlinks für jede Datei wird überprüft und mit dem im I-Node gespeicherten Wert verglichen.

5. Datenblöcke: Es wird sichergestellt, dass alle Datenblöcke, die Dateien zugeordnet sind, als belegt markiert sind und nicht in der Freiliste erscheinen.

Bei der Durchführung dieser Prüfungen können verschiedene Inkonsistenzen auftreten:

- Fehlende Blöcke: Wenn ein Block weder als belegt noch als frei markiert ist, fügt fsck ihn der Freiliste hinzu oder erstellt eine neue Datei im „Lost+Found“-Verzeichnis.
- Doppelt vorhandene Blöcke in der Freiliste: fsck bereinigt die Freiliste, indem es Duplikate entfernt.
- Blöcke, die mehreren Dateien zugeordnet sind: In diesem Fall kopiert fsck den Inhalt in einen neuen freien Block und passt einen der betroffenen I-Nodes entsprechend an.

Es ist wichtig zu beachten, dass fsck und ähnliche Tools zwar viele Inkonsistenzen beheben können, aber keine Garantie für die vollständige Wiederherstellung aller Daten bieten. In einigen Fällen können Daten unwiederbringlich verloren gehen, insbesondere wenn kritische Strukturen des Dateisystems beschädigt wurden.

Dateisysteme wie ext4 oder ZFS implementieren zusätzliche Techniken wie Journaling oder Copy-on-Write, um die Wahrscheinlichkeit von Inkonsistenzen zu reduzieren und die Wiederherstellung zu beschleunigen. Journaling-Dateisysteme protokollieren Änderungen, bevor sie tatsächlich durchgeführt werden, was eine schnellere Wiederherstellung nach einem Systemabsturz ermöglicht.

:::quiz{src="05-10-fsck-funktionsweise-und-algorithmen.quiz.json"}:::
