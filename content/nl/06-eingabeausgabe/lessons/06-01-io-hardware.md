---
title: Grondslagen van I/O-hardware
chapter: 06-eingabeausgabe
lesson: 06-01-io-hardware
order: 1
machine_translated: true
---
## Overzicht

In- en uitvoeroperaties vormen het koppelvlak tussen de abstracte wereld van softwaretoepassingen en de fysieke realiteit van de hardwarecomponenten. Dit hoofdstuk wijdt zich aan de complexe interactie tussen besturingssysteem, applicatiesoftware en de gevarieerde in- en uitvoerapparaten van een computersysteem.

We beginnen met een bespreking van de basis-I/O-hardware. Hierbij onderscheiden we tussen blokgeoriënteerde en tekengeoriënteerde apparaten en bekijken we de rol van controllers als tussenpersoon tussen besturingssysteem en periferieapparaten. Bijzondere aandacht wordt geschonken aan de verschillende toegangstechnieken, inclusief de poortgebaseerde toegang, Memory-Mapped I/O en Direct Memory Access (DMA).

Vervolgens wijden we ons toe aan de softwarematige aspecten van het in- en uitvoerbeheer. We analyseren de doelen en de lagenarchitectuur van de I/O-software en beschouwen verschillende implementatiestrategieën zoals de geprogrammeerde in-/uitvoer (programmed I/O) en de interrupt-gestuurde in-/uitvoer. De centrale rol van stuurprogramma's (drivers) en het UNIX I/O-concept worden ook uitvoerig besproken.

Daarna bekijken we nog een paar hardwarecomponenten die van bijzonder belang zijn voor de in- en uitvoer. Daartoe behoren vaste opslag, zowel in de vorm van mechanische harde schijven als moderne solid-state-drives, alsook klokken en timers die onmisbaar zijn voor de tijdsgebonden aansturing van het besturingssysteem. Op het gebied van uitvoerapparaten beschouwen we zowel de traditionele tekstmode-uitvoer als moderne grafische gebruikersomgevingen en de complexe architectuur van moderne grafische kaarten.

Tot slot wijden we ons aan de uitdagingen van I/O-scheduling en de optimalisatiestrategieën die moderne besturingssystemen toepassen om een efficiënt en eerlijk gebruik van de in- en uitvoerbronnen te waarborgen.

De in- en uitvoer (I/O) is een essentieel bestanddeel van elk computersysteem en maakt de interactie tussen de computer en zijn omgeving mogelijk. Het besturingssysteem speelt daarbij een centrale rol als beheerder van de hardware, doordat het deze initialiseert, toegangen stuurt en zorgt voor een veilige en eerlijke verdeling van de bronnen.

### In- en uitvoerapparaten

In- en uitvoerapparaten kunnen vanuit het programmeringsperspectief in verschillende klassen worden ingedeeld. Tot de invoerapparaten behoren bijvoorbeeld periferieapparaten zoals toetsenborden, muizen en sensoren, terwijl schermen, printers en robotarmen typische uitvoerapparaten vertegenwoordigen (oké, robotarmen zijn misschien nog niet zo typisch). Opslagapparaten zoals harde schijven of dvd's kunnen zowel voor invoer als voor uitvoer gebruikt worden. Een grove indeling onderscheidt tussen blokgeoriënteerde apparaten (Block Devices) en tekengeoriënteerde apparaten (Character Devices), waarbij er ook apparaten zijn die niet eenduidig zijn toe te wijden.

:::quiz{src="06-01-io-hardware.quiz.json"}:::