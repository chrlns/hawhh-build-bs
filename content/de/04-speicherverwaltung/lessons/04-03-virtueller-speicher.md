---
title: Virtueller Speicher
chapter: 04-speicherverwaltung
lesson: 04-03-virtueller-speicher
order: 3
---
Der virtuelle Speicher ist ein wichtiges Konzept moderner Betriebssysteme, das eine Abstraktion des physischen Hauptspeichers bietet. Er ermöglicht es, Programme auszuführen, die größer sind als der verfügbare physische Hauptspeicher, indem er den Adressraum eines Prozesses vom physischen Speicher entkoppelt. Das Grundprinzip besteht darin, nur die aktuell benötigten Teile eines Programms im Hauptspeicher zu halten und den Rest auf einem sekundären Speichermedium, typischerweise der SSD/Festplatte, zu lagern.

Die Hauptvorteile des virtuellen Speichers sind:

- Größere Adressräume: Programme können einen größeren Adressraum nutzen als physisch vorhanden ist.
- Vereinfachte Programmierung: Entwickler müssen sich nicht um die Verwaltung des begrenzten physischen Speichers kümmern.
- Verbessertes Multitasking: Mehr Prozesse können gleichzeitig im Speicher gehalten werden.
- Schutz: Jeder Prozess erhält einen eigenen virtuellen Adressraum, was die Isolation und damit die Sicherheit verbessert.

Die Implementierung des virtuellen Speichers basiert auf der Aufteilung des Speichers in kleine Einheiten, die zwischen Hauptspeicher und Sekundärspeicher ausgetauscht werden können. Die zwei Hauptansätze hierfür sind Paging und Segmentierung, wobei Paging aufgrund seiner Flexibilität und Effizienz in modernen Systemen dominiert.

### Paging

Paging ist eine Methode der Speicherverwaltung, bei der der virtuelle und physische Speicher in gleich große Blöcke aufgeteilt wird. Diese Blöcke werden als „Seiten“ (pages) im virtuellen Speicher und als „Seitenrahmen“ (page frames) im physischen Speicher bezeichnet. Typische Seitengrößen sind 4 KiB, 8 KiB oder 16 KiB, wobei moderne Systeme auch größere Seiten unterstützen können.

Das Paging-System verwaltet die Zuordnung von virtuellen Seiten zu physischen Seitenrahmen. Wenn ein Prozess auf eine virtuelle Adresse zugreift, die sich nicht im Hauptspeicher befindet, tritt ein Seitenfehler (page fault) auf. Das Betriebssystem lädt dann die benötigte Seite von der Festplatte in den Hauptspeicher, möglicherweise indem es eine andere Seite daraus verdrängt.

#### Abbildung virtueller auf reale Adressen

Die Abbildung von virtuellen auf physische Adressen ist ein wesentlicher Aspekt des Paging-Systems. Eine virtuelle Adresse besteht aus zwei Teilen:

- Seitennummer: Identifiziert die virtuelle Seite
- Offset: Position innerhalb der Seite

Die Umrechnung erfolgt in mehreren Schritten:

1. Extraktion der Seitennummer aus der virtuellen Adresse
2. Nachschlagen der entsprechenden Seitenrahmennummer in der Seitentabelle
3. Kombination der Seitenrahmennummer mit dem Offset zur Bildung der physischen Adresse

:::image{src="../media/paging-adressuebersetzung.svg" alt="Schema der Paging-Adressübersetzung: virtuelle Adresse in Seitennummer und Offset, Nachschlagen in der Seitentabelle, Kombination zur physischen Adresse" caption="Adressübersetzung beim Paging: Seitennummer über die Seitentabelle, Offset unverändert übernommen"}:::

*[in Arbeit]*
