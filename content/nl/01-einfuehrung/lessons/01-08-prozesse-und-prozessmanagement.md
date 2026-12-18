---
title: Processen en procesbeheer
chapter: 01-einfuehrung
lesson: 01-08-prozesse-und-prozessmanagement
order: 8
machine_translated: true
---
### Processen en procesbeheer

Processen zijn eenheden van uitvoering in een besturingssysteem. Een *proces* is in wezen een in het geheugen geladen, uitvoerbaar programma. Elk proces heeft zijn eigen adresruimte en kan andere processen starten, wat leidt tot een boomachtige structuur van processen.

Het *procesbeheer* is een van de hoofdtaken van het besturingssysteem. Het omvat het aanmaken, plannen en beëindigen van processen evenals de toewijzing van bronnen. Processen kunnen met de kernel communiceren via systeemoproepen en onderling interacteren via verschillende mechanismen van interprocescommunicatie (IPC).

Een belangrijk aspect van het procesbeheer is de *planning (scheduling)*, waarbij beslist wordt welk proces wanneer CPU-tijd ontvangt. Moderne besturingssystemen gebruiken complexe scheduling-algoritmen om een eerlijk en efficiënt gebruik van de CPU-resources te garanderen.

### Bestandssystemen

Bestandssystemen zijn een centraal concept in besturingssystemen. Ze organiseren en beheren gegevens op opslagmedia in de vorm van bestanden en mappen. In Unix-achtige systemen wordt het concept «Alles is een bestand» gebruikt, d.w.z. ook hardwarecomponenten worden als bestand (apparaatbestand) weergegeven en kunnen in veel gevallen ook als zodanig gelezen en beschreven worden.

Bestandssystemen gebruiken een hiërarchische structuur waarin bestanden in mappen georganiseerd zijn. Elk proces heeft een werkmap binnen de mapboom van een bestandssysteem. De werkmap kan via systeemoproepen gewijzigd worden. Bestandssystemen bieden abstracties zoals bestanden en mappen, onafhankelijk van de onderliggende hardware, en implementeren toegangscontrole en beveiligingsmechanismen.

Moderne besturingssystemen ondersteunen vaak meerdere bestandstypen, terwijl veel besturingssystemen hun standaardbestandssysteem hebben. Windows gebruikt bijvoorbeeld NTFS, Linux vaak ext4 en FreeBSD vertrouwt op het moderne ZFS-bestandssysteem. Veel bestandssystemen zijn intern vergelijkbaar opgebouwd en gebruiken soortgelijke concepten zoals bijv. journaling, waarbij schrijftoegangen eerst in een soort logboek worden weggeschreven, zodat bij stroomuitval de integriteit van het bestandssysteem sneller kan worden hersteld.

### Systeemoproepen

Systeemoproepen (syscalls) zijn de interface tussen applicatieprogramma's en het besturingssysteem. Ze maken de gecontroleerde toegang tot systeemresources mogelijk en vormen een kritische beveiligingsgrens tussen gebruikersmodus en kernelmodus.

Typische systeemoproepen omvatten operaties zoals het lezen en schrijven van bestanden, het aanmaken en beëindigen van processen evenals het beheren van geheugen. POSIX definieert een gestandaardiseerde interface voor systeemoproepen in Unix-achtige systemen, terwijl Windows de Win32-API als interface naar systeemfuncties aanbiedt.

:::info{title="Systeemoproepen"}
De implementatie van systeemoproepen varieert per architectuur. Bijvoorbeeld op x86-/amd64-cpu's worden systeemoproepen vaak veroorzaakt door specifieke instructies zoals `int 0x80` of `syscall`. Deze mechanismen maken de veilige overgang van de gebruikersmodus naar de kernelmodus mogelijk, waar de eigenlijke systeemfunctie wordt uitgevoerd.
:::

:::quiz{src="01-08-prozesse-und-prozessmanagement.quiz.json"}:::