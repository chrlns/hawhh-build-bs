---
title: Shortest Remaining Time Next
chapter: 02-prozesse
lesson: 02-09-shortest-remaining-time-next
order: 9
machine_translated: true
---
#### Shortest Remaining Time Next

Dit is een onderbreekbare variant van het SJF-algoritme. Hier wordt het proces met de kortste resterende uitvoeringstijd geselecteerd. Wanneer een nieuw proces binnenkomt, wordt dessen uitvoeringstijd vergeleken met de resterende tijd van het momenteel lopende proces. Is de tijd van het nieuwe proces korter, dan wordt het lopende proces onderbroken. Dit algoritme optimaliseert de reactietijd voor korte processen, maar kan eveneens leiden tot verhongering van langere processen.

#### Round-Robin

Round-Robin is een wijdverspreid algoritme voor interactieve systemen. Aan elk proces wordt een vaste tijdsleuf (Quantum) toegewezen. Wanneer deze afloopt, wordt het proces onderbroken en naar het einde van de Ready-Queue verplaatst. Deze aanpak waarborgt fairness en verhindert de monopolisatie van de CPU door afzonderlijke processen. De optimale keuze van de Quantum-grootte is belangrijk: Te korte tijdsleuven leiden tot overmatige overhead door frequente contextwissels, terwijl te lange tijdsleuven de reactietijd (interactiviteit) voor korte processen verslechteren.

Round-Robin wordt vaak in de een of andere variant ingezet, soms in combinatie met prioriteitsklassen.

:::info{title="Onderbreking van lopende processen"}
Hoe onderbreekt het besturingssysteem een lopend proces?
Dit is middels een timer-interrupt mogelijk: de kern programmeert de timer op de lengte van het Quantum en de interrupt-handler van de timer zorgt ervoor dat de scheduler wordt aangeroepen. De scheduler kan dan het volgende proces selecteren.

Er moet natuurlijk zeker zijn dat het lopende proces de interrupts niet kan deactiveren of wijzigen. In de User Mode is hem dat niet mogelijk.
:::

#### Prioriteitgebaseerde planning

Bij deze aanpak wordt aan elk proces een prioriteit toegewezen. De scheduler kiest steeds het proces met de hoogste prioriteit. Prioriteiten kunnen statisch (vast toegewezen) of dynamisch (tijdens de looptijd aangepast) zijn, of een combinatie van beide (vaste basisprioriteit met dynamische component). Vaak wordt binnen een prioriteitsklasse de Round-Robin-methode toegepast. Een uitbreiding van dit concept is het Multilevel Feedback Queueing, waarbij processen op basis van hun gedrag tussen verschillende prioriteitsklassen kunnen wisselen.

### Traditionele UNIX-planning

De traditionele UNIX-planning is gebaseerd op een Multilevel-Feedback-algoritme met Round-Robin binnen de afzonderlijke prioriteitsklassen. De prioriteiten worden regelmatig (typischerwijze eenmaal per seconde) opnieuw berekend, waarbij het CPU-verbruik, een «nice»-waarde en een basisprioriteit in acht worden genomen. Dit systeem bevoordeelt interactieve processen en stelt gebruikers in staat de prioriteit van hun processen door aanpassing van de nice-waarde te beïnvloeden.

### Windows-planning

Windows NT gebruikt eveneens een Multilevel-Feedback-systeem met 32 prioriteitsklassen, die in twee categorieën zijn onderverdeeld: «Realtime» (16-31) en «Variabel» (0-15). Het systeem schedult threads in plaats van processen. In de variabele categorie worden de prioriteiten dynamisch aangepast, waarbij de prioriteit van een thread stijgt wanneer hij op een gebeurtenis wacht, en daalt wanneer hij een hele tijdsleuf verbruikt. Windows biedt daarnaast API's die ontwikkelaars in staat stellen de prioriteiten van processen en threads te sturen.

:::quiz{src="02-09-shortest-remaining-time-next.quiz.json"}:::