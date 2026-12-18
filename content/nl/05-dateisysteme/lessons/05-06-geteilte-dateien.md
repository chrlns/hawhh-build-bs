---
title: Gedeelde bestanden
chapter: 05-dateisysteme
lesson: 05-06-geteilte-dateien
order: 6
machine_translated: true
---
Het gezamenlijke gebruik van bestanden door meerdere gebruikers of processen is een belangrijk aspect van de functionaliteit van bestandssystemen. Dit wordt mogelijk gemaakt door verschillende mechanismen zoals *Hard Links* en *Soft Links* alsmede virtuele bestandssystemen.

### Hard Links en Soft Links

Links zijn een concept in op Unix gebaseerde bestandssystemen dat het mogelijk maakt toegang te krijgen tot een bestand onder verschillende namen of op verschillende locaties in het bestandssysteem. Er zijn twee hoofdsoorten links: hard links en soft links (ook wel symbolische links bekend).

Hard links zijn directe verwijzingen naar de fysieke gegevens van een bestand. Technisch gezien is een hard link een additionele map-entry die naar dezelfde I-Node wijst als het oorspronkelijke bestand. Dit betekent dat meerdere bestandsnamen in feite hetzelfde bestand kunnen representeren. Hard links hebben enkele belangrijke eigenschappen:

- Ze kunnen alleen binnen hetzelfde bestandssysteem aangemaakt worden.
- Het oorspronkelijke bestand blijft bestaan zolang minstens één hard link ernaar verwijst.
- Wijzigingen aan het bestand via een hard link zijn direct zichtbaar voor alle andere hard links.
- Hard links kunnen niet naar mappen verwijzen.

Soft links daarentegen zijn zelfstandige bestanden die slechts het pad naar een ander bestand of een map bevatten. Ze lijken in hun werking naar de snelkoppelingen in Windows-systemen. Soft links bieden meer flexibiliteit:

- Ze kunnen over bestandssysteemgrenzen heen aangemaakt worden.
- Ze kunnen naar mappen verwijzen.
- Als het doelbestand gewist wordt, wordt de soft link ongeldig («dangling link»).

De aanmaak van links gebeurt in Unix-systemen via het `ln`-commando. Een hard link wordt aangemaakt met `ln datei1 linkdateiname1`, terwijl een soft link gegenereerd wordt met `ln -s datei1 linkdateiname1`.

Het gebruik van links biedt meerdere voordelen:

- Efficiënt geheugengebruik, omdat meerdere verwijzingen naar dezelfde gegevens mogelijk zijn.
- Flexibiliteit in de organisatie van bestanden en mappen.
- Mogelijkheid om bestanden op meerdere plekken in het bestandssysteem beschikbaar te maken zonder ze te dupliqueren.

:::quiz{src="05-06-geteilte-dateien.quiz.json"}:::