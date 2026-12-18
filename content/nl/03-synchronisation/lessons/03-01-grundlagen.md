---
title: Inleiding en grondslagen
chapter: 03-synchronisation
lesson: 03-01-grundlagen
order: 1
machine_translated: true
---
## Overzicht

In moderne besturingssystemen draaien veel processen gelijktijdig af en concurreren ze om gedeelde resources. Deze nevenlopigheid brengt aanzienlijke uitdagingen met zich mee: hoe kan de toegang tot gedeelde resources worden geregeld? Hoe kunnen problemen vermeden worden die door gelijktijdige toegang kunnen ontstaan? En wat moet er gedaan worden als er toch conflicten ontstaan?

Dit hoofdstuk gaat in op de fundamentele concepten en mechanismen voor synchronisatie van processen en threads, evenals op het probleem van deadlocks (klemmingen). We beginnen met een introductie in de problematiek en beschouwen basisconcepten zoals kritieke secties en race conditions. Vervolgens onderzoeken we verschillende oplossingsbenaderingen, van eenvoudige technieken zoals drukwachten tot geavanceerde concepten zoals semaphores, barrières en monitoren.

Een bijzondere aandacht gaat uit naar de praktische toepassing van deze concepten in reale besturingssystemen. We zullen zowel de synchronisatiemechanismen van UNIX-gebaseerde systemen als die van Windows beschouwen. Daarbij gaan we in op specifieke implementaties zoals signalen, pipes, shared memory en message queues.

Tot slot besteden we aandacht aan het onderwerp deadlocks. We onderzoeken hoe deadlocks ontstaan, welke voorwaarden daarvoor vervuld moeten zijn en welke strategieën er zijn om deadlocks te voorkomen, te vermijden of te verhelpen.

In moderne besturingssystemen is het beheren van concurrente processen en threads een centrale uitdaging. De noodzaak voor synchronisatie ontstaat uit het feit dat meerdere processen of threads gelijktijdig om gedeelde resources concurreren of op gecoördineerde wijze moeten samenwerken. Dit leidt tot complexe scenario's waarin de juiste volgorde van operaties en de exclusieve toegang tot gedeelde gegevens gewaarborgd moeten worden.

De hoofdproblemen die door synchronisatiemechanismen worden aangepakt zijn:

- Wederzijdse uitsluiting (mutual exclusion): garanderen dat op een gegeven moment slechts één proces of thread toegang heeft tot een gedeelde resource.
- Volgordesturing bij afhankelijkheden: waarborgen dat bepaalde operaties in een voorgeschreven volgorde worden uitgevoerd.
- Procescommunicatie: het mogelijk maken van gecontroleerde gegevensuitwisseling tussen processen of threads.

De uitdaging bestaat erin deze problemen efficiënt op te lossen, zonder de prestaties van het systeem te schaden of ongewenste neveneffecten zoals deadlocks of livelocks te veroorzaken.

### Kritieke secties

Een kritieke sectie (critical section) is een codegebied waarin een proces of thread toegang heeft tot gedeelde resources. Om de gegevensintegriteit te bewaren en inconsistenties te vermijden, moet ervoor worden gezorgd dat er op elk moment hoogstens één proces in een kritieke sectie bevindt.

:::image{src="../media/kritischer-abschnitt.svg" alt="Drie processen krijgen via één synchronisatiepunt toegang tot een kritieke sectie" caption="Kritieke sectie: synchronisatie zorgt ervoor dat slechts één proces tegelijk toegang heeft"}:::

:::quiz{src="03-01-grundlagen.quiz.json"}:::