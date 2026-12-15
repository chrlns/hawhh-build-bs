---
title: Virtueller Speicher
chapter: 04-speicherverwaltung
lesson: 04-02-virtueller-speicher
order: 2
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

*[in Arbeit]*

#### Seitentabellen und ihre Implementierung

Seitentabellen sind zentrale Datenstrukturen im Paging-System. Sie speichern die Zuordnung von virtuellen Seitennummern zu physischen Seitenrahmennummern. Jeder Prozess besitzt eine *eigene* Seitentabelle, die vom Betriebssystem verwaltet wird. Ein Eintrag in der Seitentabelle enthält typischerweise:

- Seitenrahmennummer
- Gültigkeitsbit (valid bit): Zeigt an, ob die Seite im Hauptspeicher ist
- Zugriffsrechte (read, write, execute)
- Referenzbit: Wird gesetzt, wenn auf die Seite zugegriffen wird
- Modifizierungsbit (dirty bit): Zeigt an, ob die Seite verändert wurde

Die Implementierung von Seitentabellen ist nicht ganz einfach, da sie bei großen Adressräumen sehr umfangreich werden können. Verschiedene Techniken werden eingesetzt, um dieses Problem zu adressieren:

- Mehrstufige Seitentabellen
- Invertierte Seitentabellen
- Hashing-Techniken

#### Mehrstufige Seitentabellen

Mehrstufige Seitentabellen sind eine Lösung für das Problem großer Seitentabellen bei umfangreichen virtuellen Adressräumen. Statt einer einzigen großen Tabelle werden mehrere kleinere Tabellen verwendet, die hierarchisch organisiert sind.

Bei einem zweistufigen System beispielsweise:

- Die virtuelle Adresse wird in drei Teile geteilt: äußerer Index, innerer Index und Offset.
- Der äußere Index verweist auf einen Eintrag in der Seitentabelle erster Ebene.
- Dieser Eintrag zeigt auf eine Seitentabelle zweiter Ebene.
- Der innere Index wählt einen Eintrag in dieser Tabelle aus, der auf den tatsächlichen Seitenrahmen verweist.

Dieser Ansatz spart Speicherplatz, da nicht alle Tabellen der zweiten Ebene ständig im Speicher gehalten werden müssen. Er erhöht jedoch die Komplexität und potenziell die Zeit für die Adressübersetzung.

#### Invertierte Seitentabellen

Invertierte Seitentabellen bieten einen alternativen Ansatz zur Verwaltung der Seitenzuordnungen, insbesondere für sehr große virtuelle Adressräume. Im Gegensatz zu konventionellen Seitentabellen, die für jede virtuelle Seite einen Eintrag haben, enthält eine invertierte Seitentabelle einen Eintrag für jeden physischen Seitenrahmen.

Jeder Eintrag in einer invertierten Seitentabelle speichert:

- Die virtuelle Seitennummer
- Die Prozess-ID des Besitzers
- Zusätzliche Verwaltungsinformationen

Der Vorteil dieses Ansatzes ist, dass die Größe der Tabelle proportional zum physischen Speicher und nicht zum virtuellen Adressraum ist. Die Herausforderung liegt jedoch in der Suche nach dem richtigen Eintrag, da die Tabelle nicht mehr direkt über die virtuelle Adresse indiziert werden kann. Typischerweise werden Hashing-Techniken verwendet, um die Effizienz der Suche zu verbessern.

#### Translation Lookaside Buffer (TLB)

Der Translation Lookaside Buffer (TLB) ist ein spezieller Cache in der Memory Management Unit (MMU), der kürzlich verwendete Übersetzungen von virtuellen zu physischen Adressen speichert. Der TLB beschleunigt den Adressübersetzungsprozess erheblich, da er häufig verwendete Übersetzungen ohne Zugriff auf die Seitentabelle im Hauptspeicher bereitstellen kann.

Der TLB funktioniert nach folgendem Prinzip:

1. Bei einer Adressübersetzung wird zuerst im TLB nachgeschaut.
2. Bei einem TLB-Treffer (hit) wird die physische Adresse direkt zurückgegeben.
3. Bei einem TLB-Fehlschlag (miss) wird die Seitentabelle konsultiert und der TLB aktualisiert.

Die Effizienz des TLB basiert auf dem Prinzip der Lokalität, da Programme dazu neigen, auf eine relativ kleine Anzahl von Seiten in kurzen Zeiträumen zuzugreifen.

### Pagingstrategien

#### Ersetzungsstrategien

Ersetzungsstrategien bestimmen, welche Seite aus dem Hauptspeicher entfernt werden soll, wenn Platz für eine neue Seite benötigt wird. Ziel ist es, die Seitenfehlerrate zu minimieren. Einige wichtige Strategien sind:

- FIFO (First-In-First-Out): Die älteste Seite wird ersetzt. Einfach zu implementieren, aber oft nicht optimal.
- LRU (Least Recently Used): Die am längsten nicht genutzte Seite wird ersetzt. Theoretisch sehr effektiv, aber aufwändig in der Implementierung.
- Clock-Algorithmus: Eine Approximation von LRU, die einfacher zu implementieren ist. Verwendet ein „Referenzbit“ für jede Seite und simuliert einen Uhrzeiger, der über die Seiten läuft.
- Random: Zufällige Auswahl der zu ersetzenden Seite. Überraschend effektiv in der Praxis und einfach zu implementieren.

Die Wahl der Ersetzungsstrategie hat erheblichen Einfluss auf die Systemleistung und muss sorgfältig an die Anforderungen und Charakteristika des Systems angepasst werden.

#### Speicherzuteilungsstrategien

Speicherzuteilungsstrategien befassen sich mit der Frage, wie viele Seitenrahmen jedem Prozess zugewiesen werden sollen. Dies ist ein Balanceakt zwischen der Maximierung der Multiprogrammierung und der Minimierung der Seitenfehlerrate. Wichtige Ansätze sind:

- Feste Zuteilung: Jedem Prozess wird eine feste Anzahl von Seitenrahmen zugewiesen. Einfach, aber unflexibel.
- Proportionale Zuteilung: Die Zuteilung basiert auf der Größe des Prozesses. Fairer, aber möglicherweise nicht optimal für die tatsächlichen Anforderungen.
- Working Set Modell: Basiert auf der Idee, dass ein Prozess effizient arbeiten kann, wenn sein „Working Set“ (die Menge der aktuell benötigten Seiten) im Hauptspeicher ist. Die Zuteilung passt sich dynamisch an den Bedarf des Prozesses an.
- Page Fault Frequency (PFF): Passt die Zuteilung basierend auf der Seitenfehlerrate des Prozesses an. Wenn die Rate zu hoch ist, werden mehr Seitenrahmen zugewiesen; wenn sie zu niedrig ist, werden Seitenrahmen entzogen.

Diese Strategien zielen darauf ab, eine optimale Balance zwischen Systemressourcen und Prozessanforderungen zu finden, um die Gesamtleistung des Systems zu maximieren.

### Implementierung in Unix und Windows

Die Implementierung des virtuellen Speichers variiert zwischen verschiedenen Betriebssystemen, hier beispielhaft die Unterschiede zwischen Unix und Windows, die jeweils unterschiedliche Ansätze verfolgen.

In Unix-basierten Systemen:

- Verwendung einer globalen Ersetzungsstrategie
- Einsatz eines „Page Daemon“, der periodisch den Speicherzustand überprüft und bei Bedarf Seiten auslagert
- Nutzung eines modifizierten Clock-Algorithmus für die Seitenersetzung
- Implementierung eines „Swapper“-Prozesses, der ganze Prozesse ein- und auslagert, um den Speicherdruck zu regulieren

In Windows:

- Verwendung einer lokalen Ersetzungsstrategie basierend auf dem *Working Set* Modell
- Jeder Prozess hat ein minimales und maximales Working Set
- Einsatz eines „Balance Set Manager“, der periodisch den Systemzustand überprüft
- Implementierung eines „Working Set Manager“, der die Größe der Working Sets der Prozesse anpasst
- Kombination von Working Set und Page Fault Frequency Strategien für eine adaptive Speicherzuteilung