---
title: Paginatakkelen en hun implementatie
chapter: 04-speicherverwaltung
lesson: 04-04-seitentabellen-und-ihre-implementierung
order: 4
machine_translated: true
---
#### Paginatakkelen en hun implementatie

Paginatakkelen zijn centrale gegevensstructuren in het paging-systeem. Zij slaan de toewijzing van virtuele paginanummers aan fysische page framenummers op. Elk proces bezit een *eigen* paginatabel die door het besturingssysteem wordt beheerd. Een entry in de paginatabel bevat typisch:

- Page framenummer
- Geldigheidsbit (valid bit): geeft aan of de pagina in het hoofdgeheugen is
- Toegangsrechten (read, write, execute)
- Referentiebit: wordt gezet wanneer op de pagina wordt toegegaan
- Wijzigingsbit (dirty bit): geeft aan of de pagina is gewijzigd

De implementatie van paginatakkelen is niet geheel eenvoudig, omdat zij bij grote adressruimtes zeer omvangrijk kunnen worden. Verschillende technieken worden ingezet om dit probleem aan te pakken:

- Meertraps paginatakkelen
- Omgekeerde paginatakkelen
- Hashing-technieken

#### Meertraps paginatakkelen

Meertraps paginatakkelen zijn een oplossing voor het probleem van grote paginatakkelen bij omvangrijke virtuele adressruimtes. In plaats van één enkele grote tabel worden meerdere kleinere tabellen gebruikt, die hiërarchisch zijn georganiseerd.

Bij een tweekapsysteem bijvoorbeeld:

- Het virtuele adres wordt in drie delen verdeeld: externe index, interne index en offset.
- De externe index verwijst naar een entry in de paginatabel van de eerste laag.
- Deze entry wijst naar een paginatabel van de tweede laag.
- De interne index kiest een entry in deze tabel uit, die naar de eigenlijke page frame verwijst.

Deze aanpak bespaart geheugenruimte, omdat niet alle tabellen van de tweede laag voortdurend in het geheugen hoeven te worden gehouden. Zij verhoogt echter de complexiteit en potentieel de tijd voor de adresomzetting.

#### Omgekeerde paginatakkelen

Omgekeerde paginatakkelen bieden een alternatieve aanpak voor het beheer van de paginatoewijzingen, in het bijzonder voor zeer grote virtuele adressruimtes. Anders dan conventionele paginatakkelen, die voor elke virtuele pagina één entry hebben, bevat een omgekeerde paginatabel één entry voor elk fysisch page frame.

Elke entry in een omgekeerde paginatabel slaat op:

- Het virtuele paginanummer
- De proces-ID van de eigenaar
- Aanvullende beheer-informatie

Het voordeel van deze aanpak is dat de grootte van de tabel evenredig is met het fysische geheugen en niet met de virtuele adresruimte. De uitdaging ligt er echter in het zoeken naar de juiste entry, omdat de tabel niet meer direct via het virtuele adres geïndexeerd kan worden. Typischerwijze worden hashing-technieken gebruikt om de efficiëntie van het zoeken te verbeteren.

:::quiz{src="04-04-seitentabellen-und-ihre-implementierung.quiz.json"}:::