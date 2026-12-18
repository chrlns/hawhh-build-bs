---
title: fsck - Werkingsprincipes en algoritmen
chapter: 05-dateisysteme
lesson: 05-10-fsck-funktionsweise-und-algorithmen
order: 10
machine_translated: true
---
### fsck - Werkingsprincipes en algoritmen

Het Unix-hulpmiddel «fsck» (File System Consistency Check) is een bijzonder uitgekiend voorbeeld van een consistentiecontrole-hulpmiddel. De werking ervan laat zich in meerdere fasen onderverdelen:

1. Superblock-controle: Allereerst wordt de superblock op geldigheid en consistentie gecontroleerd. Bij ernstige fouten kan fsck terugvallen op een back-upkopie van de superblock.

2. Vrije blokken en I-Nodes: fsck maakt twee aparte tabellen - een voor gebruikte blokken op basis van de I-Node-informatie en een voor vrije blokken aan de hand van de actuele vrijelijst. Elk blok moet precies één keer in een van de twee tabellen voorkómen.

3. Mapstructuur: De maphiërarchie wordt doorlopen (getaverseerd) om te waarborgen dat alle map-entries geldig zijn en naar bestaande I-Nodes verwijzen.

4. Linktellers: Het aantal hard links voor elk bestand wordt gecontroleerd en vergeleken met de in de I-Node bewaarde waarde.

5. Gegevensblokken: Er wordt gegarandeerd dat alle gegevensblokken die aan bestanden zijn toegewezen als bezet gemarkeerd zijn en niet in de vrijelijst voorkomen.

Bij het uitvoeren van deze controles kunnen verschillende inconsistenties optreden:

- Ontbrekende blokken: Als een blok noch als bezet noch als vrij gemarkeerd is, voegt fsck het aan de vrijelijst toe of maakt het een nieuw bestand aan in de «Lost+Found»-map.
- Dubbel voorkomende blokken in de vrijelijst: fsck ruimt de vrijelijst op door duplicaten te verwijderen.
- Blokken die aan meerdere bestanden zijn toegewezen: In dit geval kopieert fsck de inhoud naar een nieuw vrij blok en past het een van de betrokken I-Nodes dienovereenkomstig aan.

Het is belangrijk om in acht te nemen dat fsck en soortgelijke hulpmiddelen weliswaar veel inconsistenties kunnen verhelpen, maar geen garantie bieden voor het volledige herstel van alle gegevens. In sommige gevallen kunnen gegevens onherroepelijk verloren gaan, met name wanneer kritieke structuren van het bestandssysteem beschadigd zijn.

Bestandssystemen zoals ext4 of ZFS implementeren additionele technieken zoals journaling of copy-on-write om de kans op inconsistenties te verminderen en het herstel te versnellen. Journaling-bestandssystemen loggen wijzigingen voordat ze daadwerkelijk uitgevoerd worden, wat een sneller herstel na een systeemcrash mogelijk maakt.

:::quiz{src="05-10-fsck-funktionsweise-und-algorithmen.quiz.json"}:::