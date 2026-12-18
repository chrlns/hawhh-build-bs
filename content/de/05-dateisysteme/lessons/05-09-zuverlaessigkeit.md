---
title: Zuverlässigkeit von Dateisystemen
chapter: 05-dateisysteme
lesson: 05-09-zuverlaessigkeit
order: 9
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

Auch Solid State Disks (SSDs) altern mit der Zeit, sodass Datenblöcke mit der Zeit immer schwieriger lesbar werden. Aktuelle Dateisysteme wie ZFS oder btrfs speichern daher grundsätzlich Checksummen für alle Datenblöcke, sodass diese Fehler zumindest erkannt werden (wenn auch noch nicht behoben werden).

:::quiz{src="05-09-zuverlaessigkeit.quiz.json"}:::
