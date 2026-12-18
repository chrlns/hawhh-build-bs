---
title: Grondslagen
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
machine_translated: true
---
## Overzicht

Bestandssystemen vormen de interface tussen de abstracte opvatting van gegevens in applicatieprogramma's en de fysieke opslag op gegevensdragers. Ze maken een efficiënte organisatie, opslag en toegang tot gegevens mogelijk, waarbij ze tegelijkertijd de complexiteit van de onderliggende hardwarestructuren verbergen voor de gebruiker en de toepassingen.

In dit hoofdstuk zullen we de fundamentele concepten en implementatietechnieken van bestandssystemen grondig onderzoeken. We beginnen met een beschouwing van de elementaire bouwstenen - bestanden en mappen - en van de operaties die erop uitgevoerd kunnen worden. Vervolgens wijden we ons aan de verschillende methoden voor het organiseren van gegevens op opslagmedia, inclusief de concepten van aaneengesloten toewijzing (contiguous allocation), gekoppelde lijsten en indexgebaseerde structuren zoals I-Nodes.

Een bijzondere nadruk ligt op de implementatie van (eenvoudige) bestandssystemen, waarin we basisprincipes en eigenschappen onderzoeken, bijvoorbeeld het layout van typische bestandssystemen, het belang van de blokgrootte en de rol van de Master Boot Record en van partities.

Ter illustratie van de theoretische concepten zullen we twee concrete voorbeelden van bestandssystemen gedetailleerd beschouwen: het historisch betekenisvolle UNIX-V7-bestandssysteem en het iets modernere (intussen maar ook oude) Linux ext2-bestandssysteem. Deze voorbeelden zullen ons helpen de praktische uitvoering van de besproken principes te begrijpen.

Tot slot wijden we ons aan de vraag naar de betrouwbaarheid van bestandssystemen. We onderzoeken methoden voor consistentiecontrole en -herstel, in het bijzonder het fsck-hulpmiddel, en bespreken hoe bestandssystemen omgaan met potentiële inconsistenties die door systeemcrashes of hardwarefouten kunnen ontstaan.

### Bestanden en mappen

Bestandssystemen vormen de grondslag voor de persistente opslag van gegevens in moderne besturingssystemen. Ze organiseren informatie in de vorm van bestanden, die als logische eenheden van gegevens kunnen worden beschouwd. Bestanden dienen zowel als gegevensbron voor toepassingen als ook als langetermijnopslag voor applicatiegegevens. Om een efficiënt beheer mogelijk te maken, worden bestanden georganiseerd in mappen, die een hiërarchische structuur vormen.

Een map, ook wel een «Directory» of folder genoemd, vervult meerdere belangrijke functies. Het vormt een afbeelding tussen bestandsnamen en de overeenkomstige bestanden en bevat een lijst van alle bestandsnamen alsmede behorende beheergegevens. Tot deze informatie behoren typischerwijs de attributen grootte, opslagdatum, status, eventueel bestandstype alsmede eigendoms- en toegangsrechten. Mappen zelf zijn ook speciale bestanden die in de meeste bestandssystemen deel uitmaken van een hiërarchische boomstructuur.

De benaming van bestanden volgt doorgaans een schema waarbij een bestandsnaam uit een naam en een extensie bestaat, hoewel dit niet noodzakelijk is. Voor een nadere identificatie van het bestandstype worden vaak MIME-types gebruikt. Bestanden kunnen verschillende typen hebben, waarbij de meest fundamentele vorm een stroom van bytes is.

In UNIX-besturingssystemen zijn speciale apparaatbestanden ook een veelvoorkomende vorm om hardware in de gebruikersmodus beschikbaar te maken; bijvoorbeeld zijn gegevensdragers zoals harde schijven ook als *een* bestand benaderbaar. In het hoofdstuk [Invoer/uitvoer](../../pages/06-eingabeausgabe/06-01-io-hardware.html) wordt nader op dit aspect ingegaan.

:::quiz{src="05-01-grundlagen.quiz.json"}:::