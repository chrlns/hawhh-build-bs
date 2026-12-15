---
title: Grundlagen
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
---
## Überblick

Die effiziente Verwaltung des Hauptspeichers als neben des Prozessors wichtigsten Ressource ist eine wichtige Aufgaben eines Betriebssystems. In diesem Kapitel werden wir uns eingehend mit den Konzepten und Techniken der Speicherverwaltung in modernen Betriebssystemen befassen.

Wir beginnen mit den grundlegenden Anforderungen an die Hauptspeicherverwaltung und betrachten verschiedene Methoden der Adressberechnung. Dabei werden wir sehen, wie sich die Konzepte der logischen und physischen Adressen entwickelt haben und welche Rolle die Memory Management Unit (MMU) bei der Adressumsetzung spielt.

Ein Schwerpunkt des Kapitels liegt auf dem Konzept des virtuellen Speichers, das es ermöglicht, Programme auszuführen, die größer sind als der verfügbare physische Hauptspeicher. Wir werden das Paging-Verfahren im Detail untersuchen, einschließlich der Funktionsweise von Seitentabellen und des Translation Lookaside Buffers (TLB).

Besondere Aufmerksamkeit widmen wir den verschiedenen Strategien zur Verwaltung des virtuellen Speichers, insbesondere den Ersetzungs- und Speicherzuteilungsstrategien. Wir werden diskutieren, wie diese Strategien die Leistung des Systems beeinflussen und wie Phänomene wie Thrashing vermieden werden können.

Abschließend werfen wir einen Blick auf die praktische Implementierung der Speicherverwaltung in gängigen Betriebssystemen wie Unix und Windows.

### Anforderungen an die Hauptspeicherverwaltung

Die Hauptspeicherverwaltung in modernen Betriebssystemen muss verschiedene zentrale Anforderungen erfüllen. Eine wesentliche Aufgabe ist die automatische Zuweisung und Freigabe von Hauptspeicher für Prozesse. Dies entlastet den Programmierer von der manuellen Speicherverwaltung und erhöht die Effizienz der Speichernutzung. Eine weitere wichtige Anforderung ist die Verschiebbarkeit (Relokation) von Programmcode im Hauptspeicher. Dies ermöglicht eine flexible Nutzung des verfügbaren Speichers und erfordert allerdings eine dynamische Adressberechnung zur Laufzeit.

Die Kapselung jedes Prozesses durch getrennte Adressräume ist ebenfalls essentiell, um Schutz und Zugriffskontrolle zu gewährleisten. Dadurch wird verhindert, dass Prozesse unerlaubt auf den Speicherbereich anderer Prozesse zugreifen können. Schließlich muss die Hauptspeicherverwaltung auch die automatische Auslagerung von Prozessen unterstützen. Dies ermöglicht es, mehr Prozesse gleichzeitig im System zu halten, als physischer Hauptspeicher zur Verfügung steht.

### Adressberechnung

Bei der Adressberechnung unterscheidet man zwischen logischen (virtuellen) und physikalischen Adressen. Logische Adressen sind Referenzen auf Speicherplätze, ohne dass deren reale Hauptspeicheradresse bekannt ist. Eine Übersetzung in physikalische Adressen muss vom System (Betriebssystem oder Hardware) vorgenommen werden. Physikalische Adressen hingegen sind die absoluten Adressen von Speicherplätzen im realen Hauptspeicher.

Die dynamische Adressumsetzung zur Laufzeit ist eine zentrale Aufgabe der Memory Management Unit (MMU). Die MMU ist bei den meisten Computersystem inzwischen Teil der CPU. Sie bildet logische Adressen auf reale Hauptspeicheradressen ab.

Ein *historisches* Verfahren zur Adressumsetzung verwendete Basis- und Limit-Register. Das Basis-Register enthält die Startadresse des Prozess-Speicherbereichs. Die reale Adresse wird durch Addition der logischen Adresse zum Wert des Basis-Registers berechnet. Das Limit-Register definiert die Endadresse des Prozess-Speicherbereichs und dient zur Überprüfung von Schutzverletzungen.

Der Prozess des Compilierens, Linkens und Ladens eines Programms in den Hauptspeicher verdeutlicht die verschiedenen Stufen der Adressberechnung. Der Compiler erzeugt zunächst logische Adressen für die einzelnen Programm-Module. Der Linker fügt diese Module zusammen und erzeugt einen einheitlichen logischen Adressraum. Erst beim Laden des Programms werden die logischen Adressen durch Setzen des Basis-Registers auf reale Hauptspeicheradressen abgebildet.
Diese vergleichsweise einfachen Verfahren wurden durch das Konzept des virtuellen Speichers ersetzt.

### Einfache Zuweisungs- und Freigabeverfahren

Es existieren verschiedene (z. T. historische) Verfahren zur Zuweisung und Freigabe von Hauptspeicher. Bei der festen Partitionierung wird der Hauptspeicher in eine feste Anzahl von Partitionen aufgeteilt. Jeder Prozess belegt genau eine Partition. Dies ermöglicht eine einfache Verwaltung, führt aber oft zu ineffizienter Speichernutzung durch internen Verschnitt. Es gibt Varianten mit einheitlicher oder unterschiedlicher Partitionsgröße.

Die dynamische Partitionierung ist flexibler. Hier werden Partitionen in variabler Anzahl und Größe an die Prozesse angepasst. Dies ermöglicht eine effizientere Speichernutzung, erfordert aber komplexere Verwaltungsalgorithmen. Wichtige Platzierungsstrategien sind First-Fit (erste passende Partition), Next-Fit (nächste passende Partition ab letzter Zuweisung) und Best-Fit (Partition mit geringstem Verschnitt).

*[in Arbeit]*

### Implementierungsaspekte

Bei der Implementierung der Speicherverwaltung kommen verschiedene Techniken zum Einsatz. Eine Möglichkeit ist die Verwendung von Bitmaps, bei denen jeder Speichereinheit ein Bit zugeordnet wird, das den Belegungszustand anzeigt. Dies ermöglicht eine kompakte Darstellung, erschwert jedoch die Suche nach zusammenhängenden freien Bereichen.

Eine alternative Implementierung nutzt verkettete Listen („Freibereichslisten“). Hierbei wird in einer doppelt verketteten Liste für jeden freien Speicherbereich die Anfangsadresse und Länge gespeichert. Dies erleichtert die Verwaltung zusammenhängender freier Bereiche, erfordert aber mehr Verwaltungsaufwand bei Änderungen.

*[in Arbeit]*

Ein wichtiger Aspekt der Speicherverwaltung ist die Auslagerung von Prozessen. Falls nicht alle Prozesse gleichzeitig im Hauptspeicher gehalten werden können, müssen Mechanismen zur temporären Auslagerung auf Sekundärspeicher implementiert werden (Swapping).

Die fortschrittlichste (und heute gebräuchlichste) Methode ist der virtuelle Speicher, der eine automatische, für den Programmierer transparente Aufteilung und Auslagerung von Prozessteilen ermöglicht.