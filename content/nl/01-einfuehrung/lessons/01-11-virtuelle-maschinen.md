---
title: Virtuele machines
chapter: 01-einfuehrung
lesson: 01-11-virtuelle-maschinen
order: 11
machine_translated: true
---
### Virtuele machines

Virtuele machines bieden een abstractielaag boven de fysieke hardware en maken het gelijktijdig uitvoeren van meerdere besturingssystemen op een fysieke host mogelijk. Een hypervisor (of Virtual Machine Monitor) beheert de resourcetoe wijzing tussen de verschillende virtuele machines.

Deze benadering biedt aanzienlijke voordelen op het gebied van isolatie en resourcebenutting. Verschillende besturingssystemen kunnen naast elkaar op dezelfde hardware draaien, zonder elkaar te beïnvloeden. Dit is bijzonder nuttig in serveromgevingen, waar het een efficiënte consolidatie van bronnen mogelijk maakt.

De uitdagingen bij virtuele machines liggen in de overhead door de extra abstractielaag en in het complexe bronnenbeheer en de planning (scheduling) door de hypervisor. We zullen ons met het onderwerp virtualisatie bezighouden in [Hoofdstuk 8: Virtualisatie](../../pages/08-virtualisierung/08-01-vorteile.html).

### Hybride benaderingen

In de praktijk gebruiken veel moderne besturingssystemen hybride benaderingen die eigenschappen van verschillende structuren combineren. De Linux-kernel bijvoorbeeld, hoewel oorspronkelijk monolithisch ontworpen, heeft door de introductie van laadbare kernelmodules enkele eigenschappen van een modulair systeem overgenomen.

Windows NT en macOS (Darwin) zijn verdere voorbeelden van hybride kernels die proberen de voordelen van verschillende benaderingen te benutten. Ze combineren een kleine kernel met additionele diensten die deels in de kernelmodus en deels in de gebruikersmodus draaien.

Deze hybride benaderingen streven een compromis na tussen prestaties, flexibiliteit en onderhoudbaarheid. Ze laten toe de voordelen van verschillende structuren te benutten en tegelijkertijd hun respectievelijke nadelen te minimaliseren.

De keuze van de besturingssysteemstructuur hangt van verschillende factoren af, met inbegrip van het doelp platform, de prestatie-eisen en de gewenste flexibiliteit. Elke benadering heeft zijn specifieke sterke en zwakke punten.

Een besturingssysteem voor een vast gedefinieerd computersysteem, bijv. een embedded design, misschien met weinig bronnen, wordt wellicht zinvoller beheerd met een vast gedefinieerde monolithische kern dan met een flexibele, maar complexere microkernel.

:::quiz{src="01-11-virtuelle-maschinen.quiz.json"}:::