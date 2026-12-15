---
title: Seitentabellen und ihre Implementierung
chapter: 04-speicherverwaltung
lesson: 04-04-seitentabellen-und-ihre-implementierung
order: 4
---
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

:::quiz{src="04-04-seitentabellen-und-ihre-implementierung.quiz.json"}:::
