---
title: Voorbeelden van bestandssystemen
chapter: 05-dateisysteme
lesson: 05-08-dateisystem-beispiele
order: 8
machine_translated: true
---
De ontwikkeling van bestandssystemen heeft in de loop der tijd tot verschillende implementaties geleid die elk specifieke voor- en nadelen hebben. Twee voorbeelden die de grondslagen van moderne bestandssystemen hebben gelegd, zijn het UNIX-V7-bestandssysteem en het Linux ext2-bestandssysteem.

### Het UNIX-V7-bestandssysteem

Het UNIX-V7-bestandssysteem, geïntroduceerd in het jaar 1979, definieerde basisprincipes die nog altijd in veel moderne bestandssystemen worden toegepast. Het kenmerkt zich door de volgende hoofdkenmerken:

- Byte-georiënteerde bestanden (streams) die via I-Nodes worden beheerd
- Partitie-structuur met boot-blok, superblock, I-Node-tabel en gegevensblokgebied
- Gebruik van I-Nodes voor het opslaan van bestandsinformatie

Een centraal concept van het UNIX-V7-bestandssysteem is het gebruik van I-Nodes. Elke I-Node bevat de attributen van een bestand alsmede pointers naar de behorende gegevensblokken. Voor kleine bestanden worden de eerste m schijfblokken (typischerwijs 10 of 12) direct in de I-Node gerefereerd. Bij grotere bestanden komen indirecte blokken in gebruik die naar verdere pointertabellen verwijzen en daarmee het beheer van omvangrijkere bestanden mogelijk maken.

*[in uitvoering]*

Een opmerkelijke eigenschap van het UNIX-V7-bestandssysteem is de mogelijkheid om elke partitie (elk bestandssysteem) op een willekeurige plaats in de maphiërarchie in te hangen («mount»). Dit maakt een flexibele organisatie van het totale bestandssysteem over meerdere fysieke gegevensdragers heen mogelijk.

Het zoeken naar een bestand, bijvoorbeeld `/usr/ast/mbox`, gebeurt stapsgewijs door traversatie van de mapstructuur, waarbij elke stap een I-Node-access en mogelijk meerdere gegevensblok-accesses vereist.

### Het Linux ext2-bestandssysteem

Het Second Extended Filesystem (ext2) werd als opvolger van het Extended Filesystem (ext) voor Linux ontwikkeld en stelde lange tijd het standaardbestandssysteem voor veel Linux-distributies voor. Het bouwt voort op de principes van het UNIX-V7-bestandssysteem, maar voert verbeteringen in om de schaalbaarheid te verhogen en grotere bestandssystemen en bestanden te ondersteunen.

Ext2 organiseert de gegevensdrager in blokgroepen (block groups), wat het beheer van grote bestandssystemen vergemakkelijkt en de prestaties verbetert doordat samenbehorende gegevens en metadata dichter bij elkaar worden opgeslagen.

*[in uitvoering]*

Elke blokgroep bevat een kopie van de superblock en van de groep-descriptoren, gevolgd door het blok-bitmap, het I-Node-bitmap, de I-Node-tabel en de gegevensblokken.

Ext2 werkt het I-Node-concept uit door additionele velden voor uitgebreide attributen en access control lists (ACLs) in te voeren. Dit maakt een fijnere controle over bestands_toegangsrechten mogelijk en ondersteunt moderne beveiligingsvereisten.

Een ander voordeel van ext2 is zijn robuustheid ten opzichte van systeemcrashes. Hoewel het geen journaling implementeert (dit werd pas met de opvolger ext3 geïntroduceerd), biedt het hulpmiddelen zoals `e2fsck` voor de controle en het herstel van het bestandssysteem na onverwachte systeemstoringen.

### Zettabyte File System (ZFS)

*[in uitvoering]*