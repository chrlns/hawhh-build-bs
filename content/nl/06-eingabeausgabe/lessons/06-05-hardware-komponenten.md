---
title: Toelichting op afzonderlijke hardwarecomponenten
chapter: 06-eingabeausgabe
lesson: 06-05-hardware-komponenten
order: 5
machine_translated: true
---
De beschouwing van specifieke hardwarecomponenten is belangrijk voor het begrip van moderne besturingssystemen, omdat deze componenten de prestaties en functionaliteit van het totale systeem wezenlijk beïnvloeden. In deze sectie wijden we ons aan vaste opslag, klokken en timers alsook aan uitvoerapparaten en bespreken we hun betekenis voor besturingssystemen.

### Vaste opslag

Vaste opslag vormt de ruggengraat van de persistente gegevensopslag in computersystemen. Ze kunnen grofweg in twee categorieën worden ingedeeld: mechanische harde schijven en solid-state-drives (SSD's).

#### Mechanische harde schijven

Mechanische harde schijven, ook bekend als hard disks (HDD's), zijn gebaseerd op roterende magnetische schijven. De toegang tot gegevens gebeurt via bewegelijke lees-/schrijfkoppen, wat leidt tot karakteristieke toegangstijden en overdrachtssnelheden die door de mechaniek worden begrensd.

De toegang tot harde schijven vergt complexe algorithmen die factoren zoals spoortpositie, sectornummer en kopbewegingen in ogenschouw moeten nemen. Besturingssystemen implementeren vaak scheduling-algoritmen zoals SCAN of C-SCAN om de efficiëntie van de harde-schijftoegangen te optimaliseren.

#### Solid-State-Drives (SSD's)

Solid-state-drives vertegenwoordigen een nieuwere generatie opslagmedia die gebaseerd zijn op flashgeheugentechnologie. In tegenstelling tot HDD's hebben SSD's geen bewegelijke delen, wat leidt tot duidelijk kortere toegangstijden en hogere overdrachtssnelheden.

SSD's bieden willekeurige toegang (random access) tot gegevens, wat de implementatie van toegangsmechanismen vereenvoudigt. Zij stellen het besturingssysteem echter wel voor nieuwe uitdagingen, met name op het gebied van wear leveling. Doordat geheugencellen bij SSD's een beperkt aantal schrijfcycli hebben, moeten controller-algoritmen een homogene verdeling van de schrijftoegangen waarborgen om de levensduur van het medium te maximaliseren.

### Klokken en timers

Klokken en timers zijn van cruciaal belang voor de volgende aspecten van het besturingssysteem:

- Processcheduling: tijdsleuven (time slicing) voor processen worden door timers bewaakt.
- Beheer van wachttijden op hardwarebronnen
- Aansturing van de beeldverversingssnelheid bij grafische uitvoer
- Synchronisatie van processen en threads
- Balanceren van wachtrijen in het systeem

Besturingssystemen onderscheiden daarbij tussen absolute tijd (systeemtijd) en relatieve tijd (tijdintervallen voor specifieke operaties).

#### Implementatie in Linux

In de Linux-kern wordt tijd voornamelijk gemeten via de systeem-timer-interrupt. Deze interrupt wordt met een vaste frequentie opgeroepen, die als *tick-rate* wordt aangeduid en door de constante HZ gedefinieerd is. Typische waarden voor HZ liggen tussen 100 en 1000 Hz, afhankelijk van systeemarchitectuur en configuratie.

De timer-interrupt vervult meerdere belangrijke taken:

- Vernieuwing van de systeem-uptime en de systeemklok
- Balanceren van de run-queues op multiprocessorsystemen
- Controleren van de tijdsleuven van processen en initiatie van takenwisselingen
- Starten van andere, softwarematige timers
- Vernieuwing van systeemstatistieken

De keuze van de optimale tick-rate is een compromis tussen de nauwkeurigheid van de tijdsmeting en systeemoverhead door frequente interrupts. Bij een hoge tick-rate lopen de timers nauwkeuriger af en reageert het systeem interactiever op externe invoer; de totale doorvoer zal echter lager zijn door de hogere interrupt-overhead. Bij een lage tick-rate lopen timers onnauwkeuriger af en reageert het systeem niet meer zo interactief. Daarvoor zal de totale doorvoer bij rekenintensieve processen hoger zijn.

:::quiz{src="06-05-hardware-komponenten.quiz.json"}:::