---
title: Grondslagen
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
machine_translated: true
---
## Overzicht

Het efficiënte beheer van het hoofdgeheugen, naast de processor de belangrijkste bron, is een belangrijke taak van een besturingssysteem. In dit hoofdstuk gaan we uitvoerig in op de concepten en technieken van geheugenbeheer in moderne besturingssystemen.

We beginnen met de fundamentele eisen aan het hoofdgeheugenbeheer en bekijken verschillende methoden voor adresberekening. Daarbij zien we hoe de concepten van logische en fysische adressen zich hebben ontwikkeld en welke rol de Memory Management Unit (MMU) speelt bij de adresomzetting.

Een nadruk van het hoofdstuk ligt op het concept van het virtuele geheugen, dat het mogelijk maakt programma's uit te voeren die groter zijn dan het beschikbare fysische hoofdgeheugen. We onderzoeken de paging-methode in detail, inclusief de werking van paginatakkelen (page tables) en de Translation Lookaside Buffer (TLB).

Bijzondere aandacht besteden we aan de verschillende strategieën voor het beheer van het virtuele geheugen, in het bijzonder de vervangings- en geheugentoewijzingsstrategieën. We bespreken hoe deze strategieën de prestaties van het systeem beïnvloeden en hoe verschijnselen zoals thrashing kunnen worden vermeden.

Tot slot kijken we naar de praktische implementatie van geheugenbeheer in gangbare besturingssystemen zoals Unix en Windows.

### Thrashing

Thrashing is een toestand waarin een systeem het grootste deel van zijn tijd alleen nog besteedt aan het uitwisselen en weer inladen van pagina's, in plaats van nuttig werk te verrichten. Het ontstaat wanneer de gecombineerde werksets (working sets) van alle actieve processen het fysische hoofdgeheugen overschrijden: paginafouten (page faults) nemen toe, het systeem wisselt verder uit, de paginafouten nemen opnieuw toe — een vicieuze cirkel. Typische symptomen zijn een hoog uitwisselingspercentage (swap rate) bij gelijktijdig laag CPU-gebruik. Tegenmaatregelen zijn onder meer load controlling (reductie van het aantal actieve processen, bijvoorbeeld door te suspenden) alsook het working-set- en het page-fault-frequency-model, waarbij het percentage paginafouten wordt gadegeslagen en de geheugentoewijzing daarop wordt aangepast.

### Eisen aan het hoofdgeheugenbeheer

Het hoofdgeheugenbeheer in moderne besturingssystemen moet aan verschillende centrale eisen voldoen. Een wezenlijke taak is de automatische toewijzing en vrijgave van hoofdgeheugen voor processen. Dit ontlast de programmeur van het handmatige geheugenbeheer en verhoogt de efficiëntie van het geheugengebruik. Een andere belangrijke eis is de verplaatsbaarheid (relokatie) van programmecode in het hoofdgeheugen. Dit maakt flexibel gebruik van het beschikbare geheugen mogelijk, maar vergt wel een dynamische adresberekening tijdens runtime.

De insluiting van elk proces door aparte adressruimtes is ook essentieel om beveiliging en toegangscontrole te waarborgen. Daardoor wordt voorkomen dat processen onrechtmatig toegang kunnen krijgen tot het geheugengebied van andere processen. Tot slot moet het hoofdgeheugenbeheer ook de automatische uitwisseling van processen ondersteunen. Hierdoor kunnen er meer processen tegelijk in het systeem worden gehouden dan er fysisch hoofdgeheugen beschikbaar is.

:::quiz{src="04-01-grundlagen.quiz.json"}:::