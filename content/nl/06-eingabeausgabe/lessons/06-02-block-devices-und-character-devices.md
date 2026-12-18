---
title: Block Devices en Character Devices
chapter: 06-eingabeausgabe
lesson: 06-02-block-devices-und-character-devices
order: 2
machine_translated: true
---
### Block Devices en Character Devices

*Block Devices* dragen gegevens altijd blokgewijs over, doorgaans in groottes van 512 tot 32768 bytes. Een wezenlijk kenmerk is de willekeurige toegang (random access) tot deze datablokken, omdat elk blok direct adresseerbaar is. Harde schijven en SSD's zijn klassieke voorbeelden van Block Devices.

*Character Devices* verzenden of ontvangen daarentegen een continue stroom van tekens, waarbij deze niet afzonderlijk adresseerbaar zijn. Typische vertegenwoordigers zijn muizen, toetsenborden en netwerkapparaten. De toegang tot een Character Device, bijvoorbeeld het lezen van een socket, gebeurt tekensgewijs, waarbij op veel plaatsen natuurlijk (kunnen) buffers worden ingezet die ons ook het blokgewijs verwerken van de gegevens toelaten. Maar deze blokken zijn niet adresseerbaar en we ontvangen altijd alleen het volgende blok.

Het is belangrijk om op te merken dat deze indeling niet altijd eenduidig is. Sommige apparaten, zoals USB-geheugensticks, kunnen afhankelijk van de context zowel als Block Device als als Character Device functioneren.

### Controllers en hun werking

Controllers zijn essentiële componenten in de I/O-architectuur die fungeren als tussenpersoon tussen de hoofdprocessor en de in-/uitvoerapparaten. Ze kunnen op het moederbord geïntegreerd zijn, als aparte uitbreidingskaart of direct in het apparaat zelf geïmplementeerd zijn. Hun hoofdtaken omvatten het sturen en bewaken van de aangesloten apparaten.

Een typische controller heeft minimaal twee interfaces: één voor de communicatie met de processor resp. het hoofdgeheugen en één voor de aansturing van het specifieke apparaat. Daarnaast bezitten controllers doorgaans een intern geheugen (buffer) en speciale registers voor aansturing en statusbewaking.

De communicatie tussen het besturingssysteem en de controllers gebeurt via verschillende mechanismen, die in de volgende sectie nader worden toegelicht.

:::quiz{src="06-02-block-devices-und-character-devices.quiz.json"}:::