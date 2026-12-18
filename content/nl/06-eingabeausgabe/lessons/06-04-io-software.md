---
title: Grondslagen van de I/O-software
chapter: 06-eingabeausgabe
lesson: 06-04-io-software
order: 4
machine_translated: true
---
De in- en uitvoersoftware vormt een interface tussen de hardware en de applicatieprogramma's in een besturingssysteem. Ze abstracteert de complexiteit van de onderliggende hardware en biedt een uniforme interface voor applicatieprogramma's, terwijl ze tegelijkertijd het efficiënte gebruik van de bronnen waarborgt.

### Doelen en lagen van de in-/uitvoersoftware

De primaire doelen van de in-/uitvoersoftware omvatten:

- Het bieden van een uniforme interface naar de hardware, om de programmering te vereenvoudigen
- Efficiënt beheer van de bronnen en het mogelijk maken van parallelle toegangen
- Het waarborgen van veiligheidsaspecten
- Optimalisatie van de belasting van apparaten bij gelijktijdige minimalisatie van de belasting van centrale bronnen zoals CPU en geheugen

De in-/uitvoersoftware is in meerdere lagen onderverdeeld, waarbij elke laag specifieke taken vervult en voortbouwt op de daaronder liggende lagen. Een typische lagenarchitectuur zou er als volgt kunnen uitzien:

Van onder naar boven:
1. Hardwelagen (fysieke apparaten en controllers)
2. Interrupt-handler
3. Stuurprogramma's (drivers)
4. Apparaatonthankelijke I/O-software
5. Gebruikersprocessen en applicaties

:::image{src="../media/io-schichten.svg" alt="Lagenmodel van de I/O-software: toepassing, apparaatonthankelijke laag, stuurprogramma, controller, fysiek apparaat" caption="De lagen van de in-/uitvoersoftware van boven naar beneden"}:::

### Interrupts en hun afhandeling

Interrupts zijn asynchrone onderbrekingen van het normale CPU-programmaverloop en spelen een centrale rol in het efficiënte beheer van I/O-operaties. De afloop van een interruptafhandeling omvat doorgaans de volgende stappen:

1. Een apparaat signaleert een interrupt via de Programmable Interrupt Controller (PIC).
2. De CPU onderbreekt haar huidige uitvoering en veiligstelt haar toestand.
3. De bijbehorende interrupt-handler wordt uitgevoerd.
4. Na afloop van de afhandeling wordt de CPU-toestand hersteld.
5. De normale uitvoering wordt hervat.

Interrupts stellen het besturingssysteem in staat snel op gebeurtenissen te reageren, zonder voortdurend de status van apparaten te hoeven opvragen (polling).

### Stuurprogramma's

Stuurprogramma's (drivers) zijn specifieke softwarecomponenten die fungeren als interface tussen het besturingssysteem en specifieke hardware-apparaten. Zij hebben de volgende hoofdtaken:

- Initialisatie van het I/O-apparaat bij het opstarten van het systeem
- Voorbereiding en activering van I/O-operaties
- Reageren op apparaat-interrupts
- Foutafhandeling

Stuurprogramma's kunnen als eigen processen of als besturingssysteem-interne functies geïmplementeerd worden. Hun invoeging in het besturingssysteem kan door integratie in de kern, laden bij het opstarten of dynamisch laden tijdens de looptijd gebeuren.

In Linux worden stuurprogramma's vaak geïmplementeerd als kernelmodules (modules van de kern). Een dergelijke module kan met de opdrachten `insmod` of `modprobe` in de lopende kern worden geladen.

### Het UNIX I/O-concept

Het UNIX I/O-concept kenmerkt zich door eenvoud en consistentie. Wezenlijke kenmerken zijn:

- Integratie van alle apparaten in het bestandssysteem als *special files* (in de map `/dev/`)
- Gebruik van standaardfuncties zoals `open()`, `close()`, `read()`, `write()` voor de apparaattoegang
- Aanvullende `ioctl()`-functie voor apparaatspecifieke operaties
- Toegang via specifieke i-nodes met Major en Minor Device Numbers ter identificatie van apparaattype en -instantie

:::quiz{src="06-04-io-software.quiz.json"}:::