---
title: Typen virtualisatie
chapter: 08-virtualisierung
lesson: 08-02-typen
order: 2
machine_translated: true
---
### Hypervisor type 0

Een type-0-hypervisor is een hardwaregebaseerde implementatie die direct in de firmware is ingebed en niet als software wordt gerealiseerd. Dit type hypervisor maakt het mogelijk om een systeem op te splitsen in meerdere virtuele systemen met dedicated CPU's, apart werkgeheugen en eigen I/O-apparaten.

### Hypervisor type 1

Een type-1-hypervisor draait direct op de hardware in kernelmodus en implementeert eigen stuurprogramma's. Hij biedt CPU-planning, geheugenbeheer en I/O-management en maakt het uitvoeren van meerdere gastbesturingssystemen mogelijk, die niet merken dat zij gevirtualiseerd zijn.

### Hypervisor type 2

Een type-2-hypervisor draait als applicatieproces op het hostbesturingssysteem. Zowel het host- als het gastbesturingssysteem weten niet dat er virtualisatie plaatsvindt. Dit type hypervisor heeft doorgaans een slechtere totale prestatie in vergelijking met type-0- of type-1-hypervisoren en heeft administratieve privileges nodig om hardware-ondersteuningsfuncties te benutten.

:::image{src="../media/vmm-typen.svg" alt="Stackvergelijking: type 1 (bare metal) met hypervisor direct op de hardware, type 2 (gehost) met hypervisor als applicatie boven het hostbesturingssysteem" caption="Vergelijking van type-1- (bare metal) en type-2-hypervisor (gehost)"}:::

### Paravirtualisatie

Paravirtualisatie presenteert gastbesturingssystemen een vergelijkbaar, maar niet identiek hardware_systeem. Gastbesturingssystemen moeten speciaal worden aangepast om op virtuele hardware te draaien. Deze methode gebruikt eenvoudige, efficiënte apparaatabstracties en gedeelde geheugenbuffers tussen gast en VMM.

### Programming-Environment Virtualization

Programmeertalen zoals Java worden zo ontworpen dat ze in een op maat gemaakte virtuele omgeving draaien. De Java Virtual Machine (JVM) biedt specifieke methoden voor beveiligingsbeheer en geheugenbeheer en maakt platformonafhankelijke uitvoering van programma's mogelijk.

### Emulatie

Emulatie is een methode om programma's uit te voeren op een andere hardware-architectuur dan oorspronkelijk voorzien. Elke instructie van het gastsysteem wordt vertaald naar de taal van de doelhardware. Deze methode is traag en kan ongeveer 10 keer trager zijn dan native uitvoering.

### Application Container

Containers zijn een methode voor het isoleren van applicaties binnen een hostsysteem. Ze zijn lichter dan andere virtualisatiemethoden en hebben minder systeemresources nodig. Containers kunnen snel gestart en beëindigd worden, vergelijkbaar met processen. Voorbeelden zijn FreeBSD Jails, Solaris Zones en Linux LXC.

Vergelijkbare, nog lichtere containeroplossingen zoals Docker of Podman gebruiken vergelijkbare virtualisatiemethoden en laten bijvoorbeeld toe om netwerkdiensten zoals webservers effectief van het hostsysteem af te schermen.

:::quiz{src="08-02-typen.quiz.json"}:::