---
title: Grundlagen
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
---
## Überblick

Die effiziente Verwaltung des Hauptspeichers als neben des Prozessors wichtigste Ressource ist eine wichtige Aufgabe eines Betriebssystems. In diesem Kapitel werden wir uns eingehend mit den Konzepten und Techniken der Speicherverwaltung in modernen Betriebssystemen befassen.

Wir beginnen mit den grundlegenden Anforderungen an die Hauptspeicherverwaltung und betrachten verschiedene Methoden der Adressberechnung. Dabei werden wir sehen, wie sich die Konzepte der logischen und physischen Adressen entwickelt haben und welche Rolle die Memory Management Unit (MMU) bei der Adressumsetzung spielt.

Ein Schwerpunkt des Kapitels liegt auf dem Konzept des virtuellen Speichers, das es ermöglicht, Programme auszuführen, die größer sind als der verfügbare physische Hauptspeicher. Wir werden das Paging-Verfahren im Detail untersuchen, einschließlich der Funktionsweise von Seitentabellen und des Translation Lookaside Buffers (TLB).

Besondere Aufmerksamkeit widmen wir den verschiedenen Strategien zur Verwaltung des virtuellen Speichers, insbesondere den Ersetzungs- und Speicherzuteilungsstrategien. Wir werden diskutieren, wie diese Strategien die Leistung des Systems beeinflussen und wie Phänomene wie Thrashing vermieden werden können.

Abschließend werfen wir einen Blick auf die praktische Implementierung der Speicherverwaltung in gängigen Betriebssystemen wie Unix und Windows.

### Thrashing

Thrashing ist ein Zustand, in dem ein System den Großteil seiner Zeit nur noch mit dem Auslagern und Wiedereinlagern von Seiten verbringt, statt nutzbare Arbeit zu leisten. Er entsteht, wenn die kombinierten Arbeitsmengen (Working Sets) aller aktiven Prozesse den physischen Hauptspeicher übersteigen: Seitenfehltreffer (Page Faults) nehmen zu, das System lagert weiter aus, die Fehltreffer nehmen erneut zu — ein Teufelskreis. Typische Symptome sind eine hohe Auslagerungsrate bei gleichzeitig geringer CPU-Auslastung. Gegenmaßnahmen sind das Load Controlling (Reduktion der aktiven Prozesse, z. B. durch Suspenden) sowie das Working-Set- und das Page-Fault-Frequency-Modell, bei denen die Seitenfehlerquote beobachtet und die Speicherzuweisung daran angepasst wird.

### Anforderungen an die Hauptspeicherverwaltung

Die Hauptspeicherverwaltung in modernen Betriebssystemen muss verschiedene zentrale Anforderungen erfüllen. Eine wesentliche Aufgabe ist die automatische Zuweisung und Freigabe von Hauptspeicher für Prozesse. Dies entlastet den Programmierer von der manuellen Speicherverwaltung und erhöht die Effizienz der Speichernutzung. Eine weitere wichtige Anforderung ist die Verschiebbarkeit (Relokation) von Programmcode im Hauptspeicher. Dies ermöglicht eine flexible Nutzung des verfügbaren Speichers und erfordert allerdings eine dynamische Adressberechnung zur Laufzeit.

Die Kapselung jedes Prozesses durch getrennte Adressräume ist ebenfalls essentiell, um Schutz und Zugriffskontrolle zu gewährleisten. Dadurch wird verhindert, dass Prozesse unerlaubt auf den Speicherbereich anderer Prozesse zugreifen können. Schließlich muss die Hauptspeicherverwaltung auch die automatische Auslagerung von Prozessen unterstützen. Dies ermöglicht es, mehr Prozesse gleichzeitig im System zu halten, als physischer Hauptspeicher zur Verfügung steht.

:::quiz{src="04-01-grundlagen.quiz.json"}:::
