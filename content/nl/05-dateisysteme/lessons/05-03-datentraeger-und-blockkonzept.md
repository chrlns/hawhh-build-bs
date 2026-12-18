---
title: Gegevensdragers en blokconcept
chapter: 05-dateisysteme
lesson: 05-03-datentraeger-und-blockkonzept
order: 3
machine_translated: true
---
### Gegevensdragers en blokconcept

Bestandssystemen worden geïmplementeerd op fysieke gegevensdragers zoals harde schijven, SSD's, USB-sticks of geheugenkaarten. Deze gegevensdragers stellen doorgaans een lineair geheugengebied ter beschikking dat in blokken is onderverdeeld. Een blok (soms ook sector genoemd) is de kleinste adresseerbare eenheid en heeft typischerwijs een grootte van 512 bytes of 4 kilobytes. De adressering gebeurt lineair via bloknummers.

Bestandssystemen gebruiken als kleinste organisatie-eenheid vaak ook blokken die één of een veelvoud van een fysiek blok op de gegevensdrager overeenkomen. Deze blokken worden ook wel *logische* blokken genoemd.

De keuze van de logische blokgrootte is een belangrijk aspect bij de implementatie van een bestandssysteem. Een te grote blokgrootte kan leiden tot ruimteverspilling bij kleine bestanden, terwijl een te kleine blokgrootte een hoge beheerlast veroorzaakt, met name bij grote bestanden. Typische blokgroottes lopen van 1 KiB (klassiek UNIX) tot 64 KiB (MS-DOS/Windows), waarbij 4 KiB een veelgebruikte standaardgrootte is.

Om bestanden efficiënt op de gegevensdragers te organiseren, gebruiken bestandssystemen verschillende toewijzingsmethoden. Daartoe behoren de aaneengesloten toewijzing (contiguous allocation), de toewijzing via een gekoppelde lijst en het gebruik van bestands_toewijzingstabellen (FAT) of I-Nodes. Deze methoden stellen het besturingssysteem in staat de logische structuur van bestanden en mappen af te beelden op de fysieke structuur van de gegevensdragerblokken.

De implementatie van een bestandssysteem omvat ook speciale structuren zoals de Master Boot Record (MBR), partities en de superblock. De MBR bevat belangrijke informatie over het opstarten (booten) van het systeem en over de partitie-indeling van de gegevensdrager. Elke partitie kan een eigen bestandssysteem herbergen, wat flexibiliteit in de gegevensorganisatie mogelijk maakt. De superblock van een bestandssysteem bevat kritieke informatie over de structuur en eigenschappen ervan. Vaak bewaren bestandssystemen kopieën van de superblock op verschillende plekken in het bestandssysteem, om het bestandssysteem bij hardware-defecten zoals oppervlaktefouten van harde schijven weer te kunnen reconstrueren.

:::quiz{src="05-03-datentraeger-und-blockkonzept.quiz.json"}:::