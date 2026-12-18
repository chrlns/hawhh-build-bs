---
title: Strategieën tegen deadlocks
chapter: 03-synchronisation
lesson: 03-18-strategien-gegen-deadlocks
order: 18
machine_translated: true
---
### Strategieën tegen deadlocks

Er bestaan vier hoofdstrategieën in de omgang met deadlocks.

#### Deadlock-preventie

Deze strategie is erop gericht om minstens één van de vier noodzakelijke voorwaarden voor deadlocks structureel onmogelijk te maken:

- **Opheffing van de wederzijdse uitsluiting:** dit is vaak niet mogelijk, omdat veel resources exclusieve toegang vereisen.
- **Preventie van «hold and wait»:** processen moeten alle benodigde resources in één keer aanvragen. Dit kan tot inefficiënt resourcegebruik leiden.
- **Introductie van verdringing:** resources kunnen processen gedwongen ontnomen worden. Dit is voor veel resourcetypes niet praktisch.
- **Voorkoming van circulair wachten:** resources worden in een vaste volgorde aangevraagd. Dit kan de flexibiliteit van het systeem beperken, maar is vaak de enige praktische mogelijkheid bij de programmatie.

#### Deadlock-vermijding

Bij deze strategie wordt het systeem continu gemonitord om ervoor te zorgen dat het nooit in een onveilige toestand raakt die tot een deadlock zou kunnen leiden. Een bekende algoritme hiervoor is het bankiersalgoritme van Dijkstra:

- Het algoritme controleert bij elke resource-aanvraag of de toewijzing zou leiden tot een onveilige toestand.
- Een toestand geldt als veilig wanneer er een volgorde is waarin alle processen hun maximale resource-aanvragen kunnen vervullen en termineren.
- Resources worden alleen toegewezen wanneer de resulterende toestand veilig is.

Het bankiersalgoritme vereist echter voorafgaande kennis van de maximale resource-aanvragen van alle processen, wat in de praktijk vaak niet beschikbaar is.

#### Deadlock-detectie en -herstel

Deze strategie staat het optreden van deadlocks toe, maar probeert ze te detecteren en op te lossen:

- **Detectie:** het systeem wordt periodiek of bij verdenking van een deadlock geanalyseerd, vaak met behulp van resource-toewijdingsgrafieken of varianten van het bankiersalgoritme.
- **Herstel:** na de detectie van een deadlock kunnen verschillende maatregelen worden genomen:
  - Afbreking van een of meer betrokken processen
  - Gedwongen ontneming van resources
  - Rollback van processen naar een eerdere, veilige toestand

#### Besturingssysteem-heuristieken

In de praktijk gebruiken veel besturingssystemen heuristische aanpakken om deadlocks te vermijden of hun gevolgen te minimaliseren:

- Tijdmatige begrensing voor resource-beleggingen
- Prioritering van processen
- Gebruik van resource-managers (bijv. spooling voor printers)
- Regelmatige controle en beëindiging van lang geblokkeerde processen

Deze heuristieken bieden geen garantie tegen deadlocks, maar kunnen in veel praktische scenario's effectief zijn.

Samenvattend kan gesteld worden dat de keuze van de deadlock-strategie afhangt van de specifieke eisen en eigenschappen van het systeem. Terwijl deadlock-preventie en -vermijding in veiligheidkritieke systemen bevoordeeld kunnen worden, zijn in veel algemene toepassingen heuristische aanpakken vanwege hun flexibiliteit en lagere overhead vaak praktischer.

:::quiz{src="03-18-strategien-gegen-deadlocks.quiz.json"}:::