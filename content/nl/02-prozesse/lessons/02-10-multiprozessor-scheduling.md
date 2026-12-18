---
title: Multiprocessorplanning
chapter: 02-prozesse
lesson: 02-10-multiprozessor-scheduling
order: 10
machine_translated: true
---
De tot dusver beschouwde planningsalgoritmen zijn uitgegaan van de aanname dat de CPU één enkele bron is die wel of niet bezet is. Dit komt echter meestal niet overeen met de werkelijkheid, omdat inmiddels zelfs microcontrollers zijn uitgerust met meerdere CPU-kernen. In het eenvoudigste geval betreft het twee of meer van elkaar gelijksoortige CPU-kernen, zodat de bron CPU wordt verdubbeld. De scheduler moet dus nu de uitvoeringsklare processen zodanig over meerdere kernen verdelen dat deze gelijkmatig belast zijn. Eventueel moeten lopende processen ook naar een andere kern verschoven worden. Daarbij moet de scheduler ook de efficiëntie van de processor-caches in acht nemen, die bij het verschuiven naar een andere kern mogelijk ongeldig worden. Bovenendien moeten het stroomverbruik (belangrijk in het bijzonder voor mobiele apparaten) en de afwarmte in acht worden genomen, omdat dat laatste immer vaker de prestatiebegrenzende factor in computersystemen is.

Complexere CPU's voor desktopsystemen of mobiele apparaten beschikken over meerdere typen CPU-kernen, bijvoorbeeld zwakkere kernen die weinig stroom nodig hebben en sterke kernen voor maximale vermogseisen. Het is dus best een uitdaging om de verschillende eisen op heterogene CPU-kernen onder één hoed te krijgen.

### Symmetrisch multiprocessor (SMP)

*[in uitvoering]*

### Time-sharing met gemeenschappelijke prioriteitswachtrijen

Bij deze aanpak gebruikt het systeem één enkele, gemeenschappelijke Ready-Queue met prioriteitswachtrijen voor alle beschikbare CPU's. Zodra een CPU vrij wordt, wordt er het proces (of de thread) met de hoogste prioriteit uit de gemeenschappelijke queue aan toegewezen.

Deze methode biedt het voordeel van een eenvoudige implementatie en een goede lastenverdeling, omdat alle CPU's met gelijke rechten toegang tot de volledige pool van beschikbare processen kunnen krijgen. Het kan echter problemen veroorzaken wanneer processen vaak tussen verschillende CPU's wisselen, hetgeen de cache-efficiëntie kan benadelen. Ook in systemen met heterogene CPU-kernen is een gemeenschappelijke wachtrij ongunstig.

### Time-sharing met eigen prioriteitswachtrijen

In tegenstelling tot de vorige aanpak heeft elke CPU bij deze methode haar eigen prioriteitswachtrijen. Bij de creatie wordt een proces (of thread) eerst aan een bepaalde CPU toegewezen, typischerwijze aan die met de kortste wachtrij.

Een wezenlijk voordeel van deze aanpak is de verbeterde cache-affiniteit, omdat processen doorgaans op dezelfde CPU worden uitgevoerd en aldus kunnen profiteren van reeds in de cache aanwezige gegevens. Om een gelijkmatige belasting te waarborgen, is het een CPU toegestaan processen van andere CPU's te «stelen» (Work Stealing), wanneer haar eigen wachtrijen volledig leeg zijn.