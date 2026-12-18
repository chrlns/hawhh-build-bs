---
title: I/O-scheduling en optimalisatie
chapter: 06-eingabeausgabe
lesson: 06-07-io-scheduling
order: 7
machine_translated: true
---
Het efficiënte beheer van in- en uitvoeroperaties is een ander aspect van besturingssystemen. I/O-scheduling en optimalisatie zijn erop gericht om de prestaties van het totale systeem te verbeteren door de latentie te minimaliseren, de doorvoer te maximaliseren en het bronnengebruik te optimaliseren.

### Grondslagen van I/O-scheduling

I/O-scheduling betreft de volgorde waarin in- en uitvoerverzoeken worden afgehandeld. Een effectieve I/O-scheduler moet verschillende, vaak concurrente doelen in ogenschouw nemen:

- Minimalisatie van de zoektijd (bij mechanische harde schijven)
- Prioritering van tijdgevoelige verzoeken
- Fairness tussen verschillende processen
- Maximalisatie van de totale doorvoer
- Naleving van timingvoorwaarden

### I/O-scheduling-algoritmen

Er bestaan verschillende algorithmen voor I/O-scheduling die afhankelijk van het gebruiksgeval en de hardware-eigenschappen worden ingezet. Klassieke aanpakken zijn:

#### First-Come, First-Served (FCFS)

De eenvoudigste aanpak handelt verzoeken af in de volgorde van hun aankomst. Hoewel eerlijk, kan FCFS leiden tot suboptimale prestaties, met name bij mechanische harde schijven, omdat het de ruimtelijke lokaliteit niet in ogenschouw neemt.

#### Shortest Seek Time First (SSTF)

Dit algoritme kiest het verzoek uit dat de kortste zoektijd vanaf de huidige positie van de leeskop vereist. SSTF kan de doorvoer verhogen, maar brengt wel het gevaar van verhongering (starvation) van verzoeken voor ver verwijderde sectoren met zich mee.

#### SCAN (Elevator Algorithm)

Het SCAN-algoritme beweegt de leeskop in één richting over de schijf en bedient daarbij alle verzoeken voordat het zijn richting omkeert. Dit vermindert de gemiddelde wachttijd en voorkomt verhongering.

#### C-SCAN (Circular SCAN)

Een variatie op SCAN waarbij de leeskop na het bereiken van de uiterste track direct naar het begin terugkeert, zonder op de terugweg verzoeken te bedienen. Dit leidt tot een gelijkmatigere wachttijd voor alle tracks.

### Optimalisatietechnieken

Naast het scheduling zijn er verdere technieken voor optimalisatie van de I/O-prestaties:

#### Caching en buffering

Door het tussenopslaan van vaak benaderde gegevens in het hoofdgeheugen kunnen herhaalde toegangen tot langzamere opslagmedia worden vermeden. De Linux-kern gebruikt bijvoorbeeld een cache om bestandsinhouden en metadata in het RAM vooraf aan te houden.

#### Read-ahead en write-back

Read-ahead-technieken anticiperen op toekomstige leestoegangen en laden gegevens proactief in de cache. Write-back vertraagt het schrijven naar de harde schijf om meerdere schrijfacties te bundelen en het aantal fysieke I/O-operaties te reduceren.

#### I/O-merging en sorting

Buurzame of overlappende I/O-verzoeken kunnen worden samengevoegd om het aantal fysieke toegangen te reduceren. Sorting ordent de verzoeken naar hun fysieke positie op het opslagmedium om de zoektijd te minimaliseren.

### Linux I/O-schedulers

De Linux-kern biedt meerdere I/O-schedulers die afhankelijk van workload en hardware-eigenschappen kunnen worden geselecteerd:

- CFQ (Completely Fair Queuing): Verdeelt de beschikbare I/O-bandbreedte eerlijk over alle processen.
- Deadline: Garandeert een maximale latentie voor lees- en schrijfverzoeken.
- NOOP: Een eenvoudige FIFO-scheduler die voornamelijk voor solid-state-drives (SSD's) wordt gebruikt.

De keuze van de optimale scheduler hangt af van factoren zoals het type opslagmedium, de workload-karakteristiek en de eisen van de applicaties.

:::quiz{src="06-07-io-scheduling.quiz.json"}:::