---
title: Zuverlässigkeit von Dateisystemen
chapter: 05-dateisysteme
lesson: 05-05-zuverlaessigkeit
order: 5
---
Die Zuverlässigkeit von Dateisystemen ist ein wichtiger Aspekt, da Datenverluste oder -korruptionen schwerwiegende Folgen für Benutzer und Anwendungen haben können. Insbesondere unerwartete Systemabstürze oder Stromausfälle können zu Inkonsistenzen im Dateisystem führen, wenn Daten im Cache noch nicht auf den Datenträger geschrieben wurden. Um diesen Herausforderungen zu begegnen, wurden verschiedene Mechanismen zur Konsistenzprüfung und -wiederherstellung entwickelt.

### Konsistenzprüfung und -wiederherstellung

Die Grundidee der Konsistenzprüfung besteht darin, den aktuellen Zustand des Dateisystems mit dem erwarteten konsistenten Zustand zu vergleichen und bei Abweichungen korrigierend einzugreifen. Dies geschieht typischerweise durch spezielle Tools, die auf die jeweilige Dateisystemstruktur zugeschnitten sind. Beispiele hierfür sind `scandisk` für FAT-Dateisysteme, `chkdsk` für NTFS und `fsck` für Unix-basierte Systeme.

Diese Tools führen eine Reihe von Prüfungen durch, um verschiedene Arten von Inkonsistenzen zu erkennen und zu beheben. Zu den häufigsten Problemen gehören:

- Verlorene Blöcke, die weder als belegt noch als frei markiert sind
- Doppelt belegte Blöcke, die fälschlicherweise mehreren Dateien zugeordnet sind
- Inkonsistenzen in Verzeichnisstrukturen
- Fehlerhafte Dateiattribute oder Metadaten

Einige Tools prüfen auch die Datenblöcke, indem Checksummen gebildet und mit in den Metadaten gespeicherten Checksummen verglichen werden. Dies ist durchaus sinnvoll, da die Scheiben in mechanischen Festplatten im Laufe der Zeit Oberflächendefekte entwickeln. Diese Defekte sorgen dafür, dass einzelne Blöcke der Festplatte nicht mehr gelesen werden können. Da die Nutzdaten (also die Datenblöcke) einen viel größeren Anteil an den Gesamtdaten haben als die Metadaten des Dateisystems, ist es wahrscheinlicher, dass diese Fehler zuerst in den Nutzdaten auftreten, die bei der oben beschriebenen Konsistenzprüfung nicht auffallen würden.
Auch Solid State Disks (SSDs) altern mit der Zeit, sodass Datenblöcke mit der Zeit immer schwieriger lesbar werden. Aktuelle Dateisysteme wie ZFS oder btrfs speichern daher grundsätzlich Checksummen für alle Datenblöcke, sodass diese Fehler zumindest erkannt (wenn auch noch nicht behoben werden).

### fsck - Funktionsweise und Algorithmen

Das Unix-Tool „fsck" (File System Consistency Check) ist ein besonders ausgereiftes Beispiel für ein Konsistenzprüfungswerkzeug. Seine Funktionsweise lässt sich in mehrere Phasen unterteilen:

1. Superblock-Prüfung: Zunächst wird der Superblock auf Gültigkeit und Konsistenz überprüft. Bei schwerwiegenden Fehlern kann fsck auf eine Backup-Kopie des Superblocks zurückgreifen.

2. Freie Blöcke und I-Nodes: fsck erstellt zwei separate Tabellen - eine für benutzte Blöcke basierend auf den I-Node-Informationen und eine für freie Blöcke anhand der aktuellen Freiliste. Jeder Block sollte genau einmal in einer der beiden Tabellen vorkommen.

3. Verzeichnisstruktur: Die Verzeichnishierarchie wird traversiert, um sicherzustellen, dass alle Verzeichniseinträge gültig sind und auf existierende I-Nodes verweisen.

4. Linkzähler: Die Anzahl der Hardlinks für jede Datei wird überprüft und mit dem im I-Node gespeicherten Wert verglichen.

5. Datenblöcke: Es wird sichergestellt, dass alle Datenblöcke, die Dateien zugeordnet sind, als belegt markiert sind und nicht in der Freiliste erscheinen.

Bei der Durchführung dieser Prüfungen können verschiedene Inkonsistenzen auftreten:

- Fehlende Blöcke: Wenn ein Block weder als belegt noch als frei markiert ist, fügt fsck ihn der Freiliste hinzu oder erstellt eine neue Datei im „Lost+Found"-Verzeichnis.
- Doppelt vorhandene Blöcke in der Freiliste: fsck bereinigt die Freiliste, indem es Duplikate entfernt.
- Blöcke, die mehreren Dateien zugeordnet sind: In diesem Fall kopiert fsck den Inhalt in einen neuen freien Block und passt einen der betroffenen I-Nodes entsprechend an.

Es ist wichtig zu beachten, dass fsck und ähnliche Tools zwar viele Inkonsistenzen beheben können, aber keine Garantie für die vollständige Wiederherstellung aller Daten bieten. In einigen Fällen können Daten unwiederbringlich verloren gehen, insbesondere wenn kritische Strukturen des Dateisystems beschädigt wurden.

Dateisysteme wie ext4 oder ZFS implementieren zusätzliche Techniken wie Journaling oder Copy-on-Write, um die Wahrscheinlichkeit von Inkonsistenzen zu reduzieren und die Wiederherstellung zu beschleunigen. Journaling-Dateisysteme protokollieren Änderungen, bevor sie tatsächlich durchgeführt werden, was eine schnellere Wiederherstellung nach einem Systemabsturz ermöglicht.