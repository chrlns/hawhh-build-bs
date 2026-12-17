---
title: Translation Lookaside Buffer (TLB)
chapter: 04-speicherverwaltung
lesson: 04-05-translation-lookaside-buffer-tlb
order: 5
---
#### Translation Lookaside Buffer (TLB)

Der Translation Lookaside Buffer (TLB) ist ein spezieller Cache in der Memory Management Unit (MMU), der kürzlich verwendete Übersetzungen von virtuellen zu physischen Adressen speichert. Der TLB beschleunigt den Adressübersetzungsprozess erheblich, da er häufig verwendete Übersetzungen ohne Zugriff auf die Seitentabelle im Hauptspeicher bereitstellen kann.

Der TLB funktioniert nach folgendem Prinzip:

1. Bei einer Adressübersetzung wird zuerst im TLB nachgeschaut.
2. Bei einem TLB-Treffer (hit) wird die physische Adresse direkt zurückgegeben.
3. Bei einem TLB-Fehlschlag (miss) wird die Seitentabelle konsultiert und der TLB aktualisiert.

Die Effizienz des TLB basiert auf dem Prinzip der Lokalität, da Programme dazu neigen, auf eine relativ kleine Anzahl von Seiten in kurzen Zeiträumen zuzugreifen.

:::image{src="../media/tlb-ablauf.svg" alt="Ablaufdiagramm: virtuelle Adresse, TLB-Treffer liefert physische Adresse direkt, im Misserfolg wird die Seitentabelle konsultiert und der TLB ergänzt" caption="TLB-Übersetzung im Treffer- und Misserfolgsfall"}:::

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

:::quiz{src="04-05-translation-lookaside-buffer-tlb.quiz.json"}:::
