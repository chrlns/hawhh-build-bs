---
title: Wat is een besturingssysteem?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
machine_translated: true
---
## Overzicht

Besturingssystemen vormen de fundering van moderne computersystemen en spelen daarmee een centrale rol in de informaticatechnologie. Ze fungeren als vaak onzichtbare tussenpersonen, als interface tussen de hardware van een computer en de applicatieprogramma's die erop worden uitgevoerd. In dit inleidende hoofdstuk verkennen we de basisconcepten, functies en structuren van besturingssystemen, in het bijzonder van de besturingssysteem-kernels.

We beginnen met een beschouwing van de vraag *Wat is een besturingssysteem?*, om zo een begrip te ontwikkelen van de taken en het belang van deze complexe software. Vervolgens werpen we een blik op de beslist boeiende geschiedenis van de besturingssystemen, die nauw verbonden is met de ontwikkeling van de computertechnologie.

We zullen ook verschillende structuren (of architecturen) van besturingssysteem-kernels leren kennen, van monolithische systemen tot microkernels.

Tot slot zullen we in dit hoofdstuk ons toeleggen op de grondslagen van Linux, een van de belangrijkste en meest verspreide besturingssysteem-kernels vannu. Dit zal niet alleen ons begrip van de praktische toepassing van besturingssysteemconcepten verdiepen, maar ook een grondslag leggen voor de practicumopdrachten.

In het verdere verloop van dit document zullen we ons toeleggen op de basisconcepten die aan alle moderne besturingssystemen ten grondslag liggen. Daaronderwerpen procesbeheer, geheugenbeheer, bestandssystemen, beveiligingsaspecten en virtualisatie.

:::info{title="Aandachtspunten bij de implementatie van besturingssystemen"}
Dit document is geen implementatiegids voor een nieuw besturingssysteem. Toch is het beslist interessant om bij besturingssystemen onder de motorkap te kijken. Dat zullen we in het verloop van dit document letterlijk binnen de kaders van deze tekstvakken doen, wanneer het thematisch passend is.
:::

:::try{title="Aandachtspunten voor de praktijk"}
In het verloop van dit document zijn op de een of andere plek praktische dingen die je direct kunt uitproberen. Dat presenteer ik in deze tekstvakken.

Wanneer shell-opdrachten worden gegeven, let dan op het eerste teken:
`# Dies ist ein Befehl, der root-Rechte erfordert` en
`$ dies ist ein Befehl, der nur normale Benutzerrechte erfordert`.
:::

Vermoedelijk heeft elke persoon die een niet-triviaal technisch apparaat heeft gebruikt weleens contact gehad met een besturingssysteem en mogelijk ook een bepaalde voorstelling daarvan. Er is dus meer dan genoeg reden om een keer een definitie en de takenbereiken van besturingssystemen nader te bekijken.

### Definitie en taken

Een besturingssysteem is een complexe software die functioneert als interface tussen de hardware van een computer en de applicatieprogramma's (Tanenbaum/Woodhull 2006, blz. 4 v.; Tanenbaum 1995, blz. 5 v.). De complexiteit is geen noodzakelijke voorwaarde voor een besturingssysteem, maar vloeit voort uit de centrale taken die het moet vervullen:

- Initialisatie en beheer resp. organisatie van de hardwarebronnen
- Aanbod van een uniforme interface voor applicatieprogramma's
- Coördinatie van gelijktijdig lopende processen (applicaties)
- Garantiëring van de systeembeveiliging en de gegevensbescherming

Het besturingssysteem vormt daarmee de basis softwareselaag die de werking van een computer mogelijk maakt en de uitvoering van applicaties en taken stuurt.

:::quiz{src="01-01-was-ist-ein-betriebssystem.quiz.json"}:::