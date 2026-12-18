---
title: Besturingssysteem als interface naar de hardware
chapter: 01-einfuehrung
lesson: 01-02-betriebssystem-als-schnittstelle-zur-hardware
order: 2
machine_translated: true
---
### Besturingssysteem als interface naar de hardware

Het besturingssysteem functioneert als een tussenliggende laag tussen de fysieke hardware en de applicatiesoftware. Het vervult daarbij de volgende functies:

- Abstractie van de complexe hardwaredetails
- Aanbod van een gestandaardiseerde programmeerinterface (API) voor applicaties
- Beheer van de toegang tot hardwarebronnen
- Coördinatie van concurrente eisen van verschillende applicaties
- Vereenvoudiging van het hardwaregebruik voor applicatieprogramma's
- Aanbod van een uniforme interface voor verschillende hardwarecomponenten
- Mogelijk maken van portabiliteit van software tussen verschillende hardwareplatforms

In de structuur van een computersysteem ligt het besturingssysteem tussen de hardware (inclusief BIOS/firmware) en de applicatieprogramma's. Het vormt daarmee een essentiële tussenlaag die de complexiteit van de daaronder liggende hardware voor de applicaties en gebruikers verbergt.

:::image{src="../media/rechner-schichten.svg" alt="Lagenmodel: applicatieprogramma's boven het besturingssysteem boven de hardware, toegang alleen via systeemoproepen" caption="Het besturingssysteem als tussenliggende laag tussen hardware en applicaties"}:::
Applicatieprogramma's moeten in staat zijn de hardware van het computersysteem te gebruiken, anders zouden ze helemaal niet uitgevoerd kunnen worden. Om ervoor te zorgen dat deze applicatieprogramma's niet koste wat kost voor het meest uiteenlopende hardware aangepast hoeven te worden, biedt het besturingssysteem gestandaardiseerde interfaces voor applicatieprogramma's aan.

Een voorbeeld: Een teksteditor wil een bestand laden en roept daarvoor de systeemfunctie `open` op, gevolgd door `read`. Het gewenste bestand wordt geopend en de inhoud wordt aan de teksteditor teruggegeven.

Zonder die twee systeemfuncties zou een teksteditor minstens het volgende moeten doen: aan de hand van het bestandspad de fysieke schijf identificeren (bijv. een SSD), toen de SSD-controller melden dat de eerste blok van het bestandssysteem gelezen moet worden, wachten tot het blok is geladen, blok voor blok de map, submap, enz. doorzoeken, uitzoeken welke datablokken bij het bestand horen, de SSD-controller aanwijzen deze blokken te lezen, enz.

Parallel moest er zorg worden gedragen dat de muiswijzer beweegt terwijl de ongeduldige gebruiker wacht op het laden van het bestand, enzovoorts.

Je ziet: het besturingssysteem neemt de applicaties een heleboel vervelend werk uit handen! Het functioneert als een soort «uitgebreide machine» (Tanenbaum 1995, blz. 5), die de computer voor applicaties en gebruikers doet verschijnen als een abstracte, makkelijker hanteerbare eenheid. Het verbergt de complexiteit en individualiteit van de hardware-interfaces achter vereenvoudigde en gestandaardiseerde besturingssysteem-interfaces. Daardoor wordt de computer een «black box», waarvan de interne complexiteit voor de gebruiker en de applicatieprogramma's grotendeels onzichtbaar blijft.

Applicatieprogramma's kunnen zich daarmee ook betrekkelijk eenvoudig van het ene besturingssysteem naar het andere porteren, zolang de interfaces (grotendeels) gelijk blijven. De POSIX-API is zo'n gestandaardiseerde besturingssysteem-interface, die vooral in Unix-achtige systemen wordt gebruikt. Ze definieert met name systeemoproepen en shell-functies.

:::quiz{src="01-02-betriebssystem-als-schnittstelle-zur-hardware.quiz.json"}:::