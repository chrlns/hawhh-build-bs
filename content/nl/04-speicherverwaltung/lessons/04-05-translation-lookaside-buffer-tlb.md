---
title: Translation Lookaside Buffer (TLB)
chapter: 04-speicherverwaltung
lesson: 04-05-translation-lookaside-buffer-tlb
order: 5
machine_translated: true
---
#### Translation Lookaside Buffer (TLB)

De Translation Lookaside Buffer (TLB) is een speciale cache in de Memory Management Unit (MMU) die onlangs gebruikte vertalingen van virtuele naar fysische adressen opslaat. De TLB versnelt het adresomzettingsproces aanzienlijk, omdat zij vaak gebruikte vertalingen kan leveren zonder toegang tot de paginatabel in het hoofdgeheugen.

De TLB werkt volgens het volgende principe:

1. Bij een adresomzetting wordt eerst in de TLB gekeken.
2. Bij een TLB-hit (hit) wordt het fysische adres direct teruggegeven.
3. Bij een TLB-mis (miss) wordt de paginatabel geraadpleegd en de TLB bijgewerkt.

De efficiëntie van de TLB is gebaseerd op het principe van localiteit, omdat programma's de neiging hebben om in korte tijdsperioden toegang te vragen tot een relatief kleine hoeveelheid pagina's.

:::image{src="../media/tlb-ablauf.svg" alt="Diatagram van de afloop: virtueel adres, een TLB-hit levert het fysische adres direct, bij een mislukking wordt de paginatabel geraadpleegd en de TLB aangevuld" caption="TLB-omzetting in het geval van een hit en een mis"}:::

### Pagingstrategieën

#### Vervangingsstrategieën

Vervangingsstrategieën bepalen welke pagina uit het hoofdgeheugen moet worden verwijderd wanneer er plaats nodig is voor een nieuwe pagina. Het doel is het percentage paginafouten te minimaliseren. Enkele belangrijke strategieën zijn:

- FIFO (First-In-First-Out): De oudste pagina wordt vervangen. Eenvoudig te implementeren, maar vaak niet optimaal.
- LRU (Least Recently Used): De langst niet gebruikte pagina wordt vervangen. Theoretisch zeer effectief, maar arbeidsintensief in de implementatie.
- Clock-algoritme: Een benadering van LRU die eenvoudiger te implementeren is. Gebruikt een «referentiebit» voor elke pagina en simuleert een klokwijzer die over de pagina's loopt.
- Random: Willekeurige selectie van de te vervangen pagina. Verrassend effectief in de praktijk en eenvoudig te implementeren.

De keuze van de vervangingsstrategie heeft een aanzienlijke invloed op de systeemprestaties en moet zorgvuldig worden afgestemd op de eisen en karaktertrekken van het systeem.

#### Geheugentoewijzingsstrategieën

Geheugentoewijzingsstrategieën bezighouden zich met de vraag hoeveel page frames aan elk proces moeten worden toegewezen. Dit is een balanspartij tussen het maximaliseren van de multiprogrammering en het minimaliseren van het percentage paginafouten. Belangrijke aanpakken zijn:

- Vaste toewijzing: Aan elk proces wordt een vaste hoeveelheid page frames toegewezen. Eenvoudig, maar onbuigzaam.
- Proportionele toewijzing: De toewijzing is gebaseerd op de grootte van het proces. Eerlijker, maar mogelijk niet optimaal voor de werkelijke eisen.
- Working-set-model: Gebaseerd op het idee dat een proces efficiënt kan werken wanneer zijn «working set» (de hoeveelheid van de momenteel benodigde pagina's) in het hoofdgeheugen is. De toewijzing past zich dynamisch aan de behoefte van het proces aan.
- Page Fault Frequency (PFF): Past de toewijzing aan op basis van het percentage paginafouten van het proces. Als het percentage te hoog is, worden meer page frames toegewezen; als het te laag is, worden page frames ingetrokken.

Deze strategieën zijn erop gericht een optimale balans te vinden tussen systeembronnen en proceseisen, om de algehele prestaties van het systeem te maximaliseren.

:::quiz{src="04-05-translation-lookaside-buffer-tlb.quiz.json"}:::