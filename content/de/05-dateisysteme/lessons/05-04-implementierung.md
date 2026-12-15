---
title: Implementierung von Dateisystemen
chapter: 05-dateisysteme
lesson: 05-04-implementierung
order: 4
---
Die Implementierung von Dateisystemen stellt eine komplexe Aufgabe dar, bei der die logische Struktur von Dateien und Verzeichnissen auf die physische Struktur von Datenträgern abgebildet werden muss. Dabei müssen verschiedene Aspekte wie Effizienz, Zuverlässigkeit und Flexibilität berücksichtigt werden.

### Layout eines Dateisystems

Ein typisches Dateisystem-Layout besteht aus mehreren Komponenten, die auf dem Datenträger in einer bestimmten Reihenfolge angeordnet sind. Zu den wesentlichen Elementen gehören:

- Boot-Block (Master Boot Record): Enthält den Bootloader und Informationen zum Starten des Systems.
- Superblock: Speichert kritische Metadaten über das Dateisystem, wie Blockgröße, Anzahl der Blöcke und Verweise auf I-Nodes.
- I-Node-Tabelle: Eine Sammlung von I-Nodes, die Metadaten zu einzelnen Dateien enthalten.
- Datenblöcke: Der Bereich, in dem die eigentlichen Dateiinhalte gespeichert werden.

Diese Struktur kann je nach spezifischem Dateisystem variieren.

### Belegungsmethoden

Die Art und Weise, wie Dateien auf dem Datenträger organisiert werden, hat erheblichen Einfluss auf die Leistung und Effizienz des Dateisystems. Es existieren verschiedene Belegungsmethoden, die jeweils spezifische Vor- und Nachteile aufweisen.

#### Zusammenhängende Belegung

Bei der zusammenhängenden Belegung werden die Blöcke einer Datei in einem kontinuierlichen Bereich auf dem Datenträger gespeichert. Diese Methode bietet auf mechanischen Datenträgern schnelle sequentielle Zugriffe, da die Daten physisch nebeneinander liegen. Allerdings ergeben sich Probleme bei der Fragmentierung und beim Wachstum von Dateien, da möglicherweise kein ausreichend großer zusammenhängender Bereich zur Verfügung steht.

#### Verkettete Liste

Die Belegung mittels verketteter Liste verwendet Zeiger, um die Blöcke einer Datei miteinander zu verbinden. Jeder Block enthält einen Verweis auf den nächsten Block der Datei. Diese Methode ist flexibel bei der Zuweisung von Speicherplatz, kann jedoch zu Leistungseinbußen bei zufälligen Zugriffen führen, da die gesamte Kette durchlaufen werden muss.

#### File Allocation Table (FAT)

Die File Allocation Table (FAT) ist eine Weiterentwicklung der verketteten Liste, bei der die Verkettungsinformationen in einer separaten Tabelle gespeichert werden. Die FAT enthält für jeden Block des Datenträgers einen Eintrag, der entweder auf den nächsten Block einer Datei verweist oder das Ende der Datei markiert. Diese Methode ermöglicht schnellere Zugriffe als die einfache verkettete Liste, da die Verkettungsinformationen im Hauptspeicher gehalten werden können.

#### I-Nodes

Das I-Node-System, das in vielen Unix-basierten Dateisystemen verwendet wird, speichert Metadaten und Blockverweise in einer separaten Datenstruktur, dem I-Node. Ein I-Node enthält Informationen wie Dateigröße, Zugriffsrechte und Zeitstempel sowie direkte und indirekte Verweise auf die Datenblöcke der Datei. Dieses System ermöglicht effiziente Zugriffe auf Dateien unterschiedlicher Größe und unterstützt Funktionen wie harte Links.

:::quiz{src="05-04-implementierung.quiz.json"}:::
