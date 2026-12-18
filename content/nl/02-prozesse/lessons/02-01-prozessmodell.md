---
title: Procesmodel
chapter: 02-prozesse
lesson: 02-01-prozessmodell
order: 1
machine_translated: true
---
## Overzicht

Processen zijn een fundamenteel concept in moderne besturingssystemen en vormen de basis voor de uitvoering van programma's, hetgeen in wezen de hoofdtak van computersystemen is.

We beginnen met een beschouwing van het procesmodel, dat de abstractie van een lopend programma vertegenwoordigt. Vervolgens onderzoeken we de verschillende toestanden die een proces gedurende zijn levenscyclus kan doorlopen, evenals de mechanismen voor procescreatie.

De nadruk ligt op het concept van threads, die als lichtgewicht processen een efficiënte parallelle uitvoering binnen één proces mogelijk maken.

De implementatie van processen en threads in verschillende besturingssystemen, in het bijzonder in Unix/Linux en Windows, wordt ook behandeld. Dit geeft ons inzicht in de praktische aspecten van procesbeheer in werkelijke systemen.

Tot slot wijden we ons aan het onderwerp procesplanning. We zullen verschillende planningsalgoritmen voorstellen en hun geschiktheid voor verschillende scenario's evalueren. Bijzondere aandacht wordt besteed aan de Completely Fair Scheduler (CFS), die in moderne Linux-systemen wordt ingezet.

### Proces als abstractie

Een proces vertegenwoordigt een abstractie in moderne besturingssystemen. Het kan gedefinieerd worden als een programma in uitvoering, dus een actieve instantie van een programma dat op een computer draait. Een programma kan dus in meerdere processen actief zijn. Beschouwd is een proces een eenheid waaraan processorstijd kan worden toegewezen en die door de processor wordt uitgevoerd.

Deze activiteiteneheid laat zich karakteriseren door meerdere componenten:

- een uitvoeringsdraad, vertegenwoordigd door de instruktietailer (Program Counter), die naar de juist (of als volgende) uit te voeren instructie verwijst,
- een toestand die volgt uit de inhouden van de processorregisters en verschillende systabellen,
- en toegewezen hulpmiddelen zoals CPU-tijd, hoofdgeheugen en open bestanden (ressourcen).

De abstractie van het proces stelt het besturingssysteem in staat om meerdere programma's quasi-parallel uit te voeren, doordat het de beschikbare bronnen (in het bijzonder de CPU) dynamisch verdeelt tussen de actieve processen. Dit is de basis voor het concept van multiprogrammering.

:::quiz{src="02-01-prozessmodell.quiz.json"}:::