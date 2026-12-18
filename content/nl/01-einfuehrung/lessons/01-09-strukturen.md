---
title: Besturingssysteemstructuren
chapter: 01-einfuehrung
lesson: 01-09-strukturen
order: 9
machine_translated: true
---
De structuur van een besturingssysteem bepaalt medebepalend zijn prestaties, flexibiliteit, veiligheid en onderhoudbaarheid. In de loop van de ontwikkeling van besturingssystemen hebben zich verschillende benaderingen ontwikkeld, elk met specifieke voor- en nadelen. In dit hoofdstuk zullen we de belangrijkste besturingssysteemstructuren onderzoeken en hun eigenschappen vergelijken.

### Monolithische systemen

Monolithische systemen vertegenwoordigen de traditionele benadering van de besturingssysteemarchitectuur. In deze structuur draait het hele besturingssysteem als «een programma» in de kernelmodus. Alle functies van het besturingssysteem zijn nauw met elkaar verweven en delen een gemeenschappelijke adresruimte. Dit leidt tot een zeer efficiënte communicatie tussen de verschillende delen van het systeem, omdat functieaanroepen direct en zonder overhead kunnen plaatsvinden. Technisch zijn alle delen van de kernel in één programma gelinkt.

Vroege versies van Unix en de Linux-kernel (hoewel de moderne Linux-kernel als hybride kernel kan worden beschouwd) zijn voorbeelden van monolithische systemen. Het grootste voordeel van deze structuur ligt in hun prestaties, omdat de directe toegang tot hardwarebronnen en de nauwe integratie van alle componenten een snelle uitvoering mogelijk maken.

Echter, deze structuur brengt ook aanzienlijke nadelen met zich mee. De complexiteit en de veelvuldige afhankelijkheden tussen de functies maken monolithische systemen moeilijk onderhoudbaar en uitbreidbaar. Een fout in een deel van het systeem kan potentieel het hele systeem laten crashen, wat de stabiliteit en betrouwbaarheid schaadt.

:::quiz{src="01-09-strukturen.quiz.json"}:::