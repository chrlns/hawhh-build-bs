---
title: Microkernels
chapter: 01-einfuehrung
lesson: 01-10-mikrokerne
order: 10
machine_translated: true
---
### Microkernels

Als reactie op de nadelen van monolithische systemen ontwikkelde de microkernel-benadering zich. Bij deze structuur bevat de kernel alleen de minimaal noodzakelijke functies, terwijl het grootste deel van de besturingssysteemdiensten in de gebruikersmodus wordt uitgelagerd.

De microkernel is typischerwijs verantwoordelijk voor basistaken zoals het procesbeheer, eenvoudige interprocescommunicatie en basisgeheugenbeheer. Andere diensten zoals bestandssystemen, stuurprogramma's en networkprotocollen draaien als aparte processen in de gebruikersmodus (of in een modus met verminderde rechten, zoals ring 1/2 bij de x86-architectuur).

Deze modulaire structuur biedt verschillende voordelen. Ze verbetert de systeemstabiliteit, omdat een fout in een dienst niet per se het hele systeem schaadt. Bijvoorbeeld kan een gecrashte dienst door de kernel eenvoudig opnieuw gestart worden. Diensten lopen gescheiden, een toegang van een dienst tot een andere is alleen via gedefinieerde interfaces mogelijk. Bovendien vereenvoudigt de modulaire structuur de uitbreidbaarheid en onderhoudbaarheid van het systeem, omdat componenten makkelijker vervangen of bijgewerkt kunnen worden.

De prijs voor deze flexibiliteit is echter in vergelijking met de monolithische kern vaak een lagere prestatie door de overhead van frequente contextwissels (d.w.z. de wissel tussen lopende programma's) en interprocescommunicatie (communicatie tussen lopende programma's). De wissel tussen verschillende bevoegdhedsniveaus, bijv. tussen ring 0 en ring 3, was bij oude processorarchitecturen vanuit prestatie-oogstig ongunstig, omdat in veel gevallen bij deze wissels caches geannulleerd (geïnvalideerd) moesten worden, zodat niet per ongeluk gegevens van een bevoegdhedsniveau in een ander zichtbaar waren. Dit is door het markeren (taggen) van de cache-lines vandaag de dag in de regel niet meer nodig (ARM 2009).

Bekende voorbeelden van microkernel-systemen zijn MINIX[^fn1] of GNU Hurd[^fn2].

### Client-server-model

Het client-server-model werkt het microkernel-concept uit en is bijzonder geschikt voor verdeelde systemen en grote cluster-rekeners. In deze structuur is het systeem gebaseerd op een microkernel, maar diensten kunnen via een netwerk worden aangeboden.

Deze architectuur maakt een hoge schaalbaarheid en flexibiliteit mogelijk, omdat diensten dynamisch kunnen worden toegevoegd of verwijderd en zelfs over meerdere fysieke machines kunnen verdeeld zijn. Het is bijzonder goed geschikt voor applicaties in verdeelde omgevingen en cloud-computing-scenario's.

De uitdagingen bij dit model liggen in de complexiteit van de communicatie en de synchronisatie tussen de verdeelde componenten, alsook in de in ieder geval hogere latenties bij de netwerkcommunicatie.


[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/

:::quiz{src="01-10-mikrokerne.quiz.json"}:::