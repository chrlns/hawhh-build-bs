---
title: Misbruik van beveiligingslekken
chapter: 07-sicherheitsaspekte
lesson: 07-08-sicherheitsluecken
order: 8
machine_translated: true
---
Het misbruik van beveiligingslekken in besturingssystemen en applicaties vormt een serieuze bedreiging voor de integriteit en veiligheid van computersystemen. In dit deel worden verschillende technieken voor het misbruik van zwakke punten besproken, evenals tegenmaatregelen die in moderne besturingssystemen geïmplementeerd zijn.

### Bufferoverflow-aanvallen

Bufferoverflow-aanvallen behoren tot de klassieke technieken om beveiligingslekken in software-systemen uit te buiten. Bij dit soort aanval wordt meer gegevens in een buffer geschreven dan deze kan opnemen, waardoor aangrenzende geheugengebieden worden overschreven. Dit kan ertoe leiden dat de aanvaller de control flow van het programma manipuleert en eigen code ter uitvoeringbrengt.

Een typisch voorbeeld van een bufferoverflow is het gebruik van onveilige functies zoals `strcpy` in C, die geen controle van de buffergrootte uitvoeren. Door gerichte overschrijving van het retouradres op de stack kan een aanvaller de uitvoering van het programma naar een willekeurig adres omleiden, typischerwijze naar gesmokkelde schadelijke code.

### Data Execution Prevention en Return-to-libc

Als reactie op bufferoverflow-aanvallen is Data Execution Prevention (DEP) ingevoerd. Moderne CPU's ondersteunen dit door de NX-bit (No-eXecute), dat voorkomt dat gegevens in niet-code-segmenten kunnen worden uitgevoerd. Dit maakt het voor aanvallers moeilijker om gesmokkelde code rechtstreeks uit te voeren.

Als antwoord op deze maatregel ontwikkelden aanvallers de «Return-to-libc»-techniek. In plaats van eigen code te smokkelen, wordt het retouradres zo gemanipuleerd dat het naar een reeds in het geheugen aanwezige bibliotheksfunctie wijst. Een veelvoorkomend doel is de `system()`-functie in de C-standaardbibliotheek, die het mogelijk maakt willekeurige shell-opdrachten uit te voeren.

### Code-reuse-aanvallen

Code-reuse-aanvallen, zoals Return-Oriented Programming (ROP), stellen een verdere ontwikkeling van de return-to-libc-benadering voor. Bij deze techniek zoekt de aanvaller naar korte codesequenties (zogenoemde *gadgets*) in de aanwezige programmacode die eindigen met een return-instructie. Door handige koppeling van deze gadgets kan complex gedrag worden geproduceerd zonder eigen code te smokkelen.

Deze soort aanval is bijzonder effectief tegen systemen met geactiveerde Data Execution Prevention, omdat er alleen reeds aanwezige, uitvoerbare code wordt gebruikt.

### Address Space Layout Randomization (ASLR)

Om code-reuse-aanvallen te bemoeilijken, is de Address Space Layout Randomization (ASLR) ingevoerd. ASLR randomiseert de geheugenadressen van programmsegmenten en bibliotheken bij elke programmastart. Dit maakt het voor aanvallers moeilijker om de exacte adressen van functies of gadgets vooruit te zeggen.

Hoewel ASLR de veiligheid aanzienlijk verbetert, is het niet onoverwinnelijk. Aanvallers hebben technieken ontwikkeld om ASLR te omzeilen, bijvoorbeeld door het uitbuiten van geheugenlekken of door herhaalde aanvallen die een beroep doen op statistische kansberekeningen.

### Aanvallen zonder wijziging van de control flow

Niet alle aanvallen zijn erop gericht om de control flow van een programma te veranderen. Sommige aanvallen manipuleren in plaats daarvan gegevenswaarden om het gedrag van het programma te beïnvloeden of gevoelige informatie te extraheren. Dit soort aanvallen, vaak aangeduid als «Data-Only Attacks», zijn bijzonder moeilijk te herkennen en te voorkomen, omdat zij geen duidelijke anomalieën in de programmaloop veroorzaken.

:::quiz{src="07-08-sicherheitsluecken.quiz.json"}:::