---
title: Threads
chapter: 02-prozesse
lesson: 02-05-threads
order: 5
machine_translated: true
---
Threads, ook wel aangeduid als «lichtgewicht processen», vertegenwoordigen een verdere abstractie in moderne besturingssystemen. Een thread kan gedefinieerd worden als een onafhankelijk subproces dat binnen een gewoon proces (programma) loopt. In tegenstelling tot volledige processen delen alle threads van een proces dezelfde adresruimte, wat hun toestaat om gezamenlijke variabelen en bronnen te benaderen. Elke thread heeft een eigen programteller, stack en statusinformatie, hetgeen wordt aangeduid als een eigen «uitvoeringsdraad» (daarvandaar ook de term *thread*).

### Verschillen tussen processen en threads

Threads hebben ten opzichte van processen enkele voordelen:

- Vereenvoudigde programmering van parallelle acties binnen één applicatieprogramma: in vele programmeertalen is het eenvoudiger om binnen het proces nieuwe threads te starten en met hen samen te werken (bijvoorbeeld de klasse `Thread` in Java).
- Efficiënte samenwerking via het gemeenschappelijke geheugen van het proces: omdat alle threads de adresruimte van het bovenliggende proces delen, kunnen bijvoorbeeld variabelen gezamenlijk gebruikt worden. Ook al moeten hier synchronisatiestructures ingezet worden, deze vorm van samenwerking is voor veel probleemstellingen efficiënter dan op procesniveau (bijv. via Pipes).
- Versnelde uitvoering van parallelle acties door snellere threadcreatie en -beëindiging in vergelijking met processen: omdat bij de creatie van threads minder geheugensgebieden (alleen stack) gereserveerd hoeven te worden, is de creatie van threads vaak sneller dan die van nieuwe processen.
- Snellere omschakeling tussen threads van een proces dan tussen verschillende processen: de contextwissel tussen threads van een proces lukt iets sneller, omdat in de processor in wezen alleen de programteller, stackpointer en de andere registers gewisseld hoeven te worden.

Hoewel threads en processen beide uitvoeringseenheden vertegenwoordigen, zijn er nog deze aspecten in acht te nemen:

- Brongebruik: Een proces is een container voor bronnen en kan meerdere threads bevatten. Threads binnen een proces delen deze bronnen, inbegrepen de adresruimte, open bestanden en systeemresources.
- Isolatie: Processen bieden een sterkere isolatie, omdat een fout in een proces doorgaans niet direct andere processen beïnvloedt. Bij threads kan een fout in een thread het volledige proces benadelen.

Een nuttige analogie ter verduidelijking van de verhouding tussen processen en threads is de vergelijking met een huis (proces) en zijn bewoners (threads). Het huis voorziet zijn bewoners in de inrichting (bronnen), terwijl de bewoners deze gezamenlijk gebruiken en binnen het huis handelen.

:::quiz{src="02-05-threads.quiz.json"}:::