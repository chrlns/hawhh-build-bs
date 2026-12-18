---
title: Implementatie van bestandssystemen
chapter: 05-dateisysteme
lesson: 05-04-implementierung
order: 4
machine_translated: true
---
De implementatie van bestandssystemen vormt een complexe taak waarbij de logische structuur van bestanden en mappen moet worden afgebeeld op de fysieke structuur van gegevensdragers. Daarbij moeten verschillende aspecten zoals efficiëntie, betrouwbaarheid en flexibiliteit in acht genomen worden.

### Layout van een bestandssysteem

Een typisch bestandssysteem-layout bestaat uit meerdere componenten die op de gegevensdrager in een bepaalde volgorde zijn gerangschikt. Tot de wezenlijke elementen behoren:

- Boot-blok (Master Boot Record): Bevat de bootloader en informatie over het opstarten van het systeem.
- Superblock: Bewaart kritieke metadata over het bestandssysteem, zoals blokgrootte, aantal blokken en verwijzingen naar I-Nodes.
- I-Node-tabel: Een verzameling van I-Nodes die metadata over afzonderlijke bestanden bevatten.
- Gegevensblokken: Het gebied waar de eigenlijke bestandsinhoud wordt opgeslagen.

Deze structuur kan per specifiek bestandssysteem variëren.

### Toewijzingsmethoden

De wijze waarop bestanden op de gegevensdrager georganiseerd worden, heeft aanzienlijke invloed op de prestaties en de efficiëntie van het bestandssysteem. Er bestaan verschillende toewijzingsmethodes die elk specifieke voor- en nadelen hebben.

#### Aaneengesloten toewijzing

Bij de aaneengesloten toewijzing worden de blokken van een bestand in een aaneengesloten gebied op de gegevensdrager opgeslagen. Deze methode biedt op mechanische gegevensdragers snelle sequentiële accesses, omdat de gegevens fysiek naast elkaar liggen. Er doen zich echter problemen voor bij fragmentatie en bij de groei van bestanden, omdat mogelijk geen voldoende groot aaneengesloten gebied beschikbaar is.

#### Gekoppelde lijst

De toewijzing via een gekoppelde lijst gebruikt pointers om de blokken van een bestand met elkaar te verbinden. Elk blok bevat een verwijzing naar het volgende blok van het bestand. Deze methode is flexibel bij het toekennen van opslagruimte, maar kan leiden tot prestatieverlies bij willekeurige accesses, omdat de gehele keten doorlopen moet worden.

#### File Allocation Table (FAT)

De File Allocation Table (FAT) is een verdere ontwikkeling van de gekoppelde lijst, waarbij de verbindingsinformatie in een aparte tabel wordt opgeslagen. De FAT bevat voor elk blok van de gegevensdrager een entry die ofwel naar het volgende blok van een bestand verwijst ofwel het einde van het bestand markeert. Deze methode maakt snellere accesses mogelijk dan de eenvoudige gekoppelde lijst, omdat de verbindingsinformatie in het hoofdgeheugen gehouden kan worden.

#### I-Nodes

Het I-Node-systeem, dat in veel op Unix gebaseerde bestandssystemen wordt gebruikt, bewaart metadata en blokverwijzingen in een aparte gegevensstructuur, de I-Node. Een I-Node bevat informatie zoals bestandsgrootte, toegangsrechten en tijdstempels alsmede directe en indirecte verwijzingen naar de gegevensblokken van het bestand. Dit systeem maakt efficiënte accesses naar bestanden van verschillende grootte mogelijk en ondersteunt functies zoals harde links (hard links).

:::quiz{src="05-04-implementierung.quiz.json"}:::