---
title: Geschichte der Betriebssysteme
chapter: 01-einfuehrung
lesson: 01-02-geschichte
order: 2
---
Die Entwicklung von Betriebssystemen ist eng mit der Evolution der Computerhardware verknüpft. Von den frühen Tagen der Röhrencomputer bis hin zu den modernen, allgegenwärtigen Computersystemen wurden an jede Generation von Betriebssystemen neue Anforderungen gestellt, die damit die Entwicklung der Betriebssysteme gelenkt hat.

### Erste Generation (1945-1955): Röhren und Steckkarten

Die erste Generation der Computersysteme war geprägt von Vakuumröhren und Relais. In dieser Ära gab es noch keine Betriebssysteme im heutigen Sinne. Computer wie der Zuse Z3[^fn1] und ENIAC[^fn2] (siehe Abbildung ENIAC) dominierten diese Epoche. Diese Maschinen waren riesig, füllten ganze Räume und waren äußerst kostspielig in Anschaffung und Betrieb (Strom!). Programme wurden direkt in Maschinensprache erstellt und manuell in den Computer eingegeben, oft durch physisches Umstecken von Kabeln und Schaltern (ENIAC) oder das Einlesen von Lochstreifen (Zuse Z3).

:::image{src="images/ENIAC1.jpeg" alt="ENIAC auf einem Bild der US-Armee, im Vordergrund eine der ersten Programmiererinnen" caption="ENIAC auf einem Bild der US-Armee (gemeinfrei), im Vordergrund ist eine der ersten Programmiererinnen zu sehen, Betty Holberton."}:::

Jeder Benutzer hatte exklusiven Zugriff auf den gesamten Computer für einen bestimmten Zeitraum. Die Bedienung erforderte tiefgreifendes technisches Wissen und war äußerst zeitaufwendig. Die Leistung dieser frühen Computer sehr gering, aber sie legten den Grundstein für die kommenden Entwicklungen.

### Zweite Generation (1955-1965): Transistoren und Stapelverarbeitung

Mit der Einführung von Transistoren begann die zweite Generation der Computersysteme. Transistoren ersetzten die unzuverlässigen und energiehungrigen Vakuumröhren, was zu kleineren, zuverlässigeren und energieeffizienteren Computern führte. In dieser Ära wurde die Stapelverarbeitung (Batch Processing) eingeführt, um die Effizienz zu steigern.

Einfache Betriebssysteme entstanden, die hauptsächlich für das Laden und Ausführen von Jobs zuständig waren. Diese frühen Betriebssysteme automatisierten den Prozess des Ladens und Ausführens von Programmen, was die Auslastung der teuren Computerhardware verbesserte. Fortran und andere höhere Programmiersprachen wurden entwickelt, was die Programmierung vereinfachte und den Zugang zu Computern für eine breitere Gruppe von Anwendern öffnete.

### Dritte Generation (1965-1980): ICs und Mehrprogrammbetrieb

Die dritte Generation brachte signifikante Fortschritte in der Computertechnologie und Betriebssystementwicklung. Integrierte Schaltkreise (ICs) ermöglichten leistungsfähigere und kompaktere Computer. Eine der wichtigsten Innovationen dieser Ära war die Einführung des Mehrprogrammbetriebs, der die parallele Ausführung mehrerer Jobs auf einem System ermöglichte.

Die IBM System/360 Serie (siehe Abbildung IBM System/360) war auf dem Markt mit einer Familie kompatibler Computer unterschiedlicher Leistungsklassen äußerst erfolgreich. Für diese Serie wurde das erste umfassende Betriebssystem, OS/360, entwickelt. Dieses System war ein wichtiger Meilenstein in der Betriebssystementwicklung in Sachen Funktionalität und Komplexität.

:::image{src="images/360-91-panel.jpg" alt="IBM System/360 Modell 91 Bedienerkonsole bei der NASA" caption="BM System/360 Modell 91 Bedienerkonsole bei der NASA, irgendwann in den späten 1960er Jahren."}:::

Parallel dazu entstanden Time-Sharing-Systeme wie CTSS (Compatible Time-Sharing System) am MIT und MULTICS, die interaktives Arbeiten am Computer ermöglichten. Diese Systeme erlaubten mehreren Benutzern, gleichzeitig an einem Computer zu arbeiten, was die Grundlage für moderne Multitasking-Betriebssysteme legte. Auch das Ur-UNIX-System entstand zu dieser Zeit, das noch heute in Form von diversen BDSUnix-Varianten (FreeBSD, OpenBSD, NetBSD, etc.) verbreitet ist.

### Vierte Generation (seit 1980): Personal Computer

Die vierte Generation markierte den Beginn des Personal-Computer-Zeitalters. Hochintegrierte Schaltkreise mit Millionen von Transistoren ermöglichten leistungsstarke, erschwingliche PCs (als Nachfolger der Heimcomputer). Allzweck-CPUs, beginnend mit dem Intel 8086/8088 (16bit CPUs, ab 1978), bildeten die Grundlage für den PC-Boom (IBM PC, ab 1981).

In dieser Ära entstanden Betriebssysteme wie CP/M, DOS (später MS-DOS), Windows und Mac OS, die den Markt dominierten. Diese Systeme brachten Computer in die Häuser und Büros von Millionen von Menschen und veränderten die Art und Weise, wie wir arbeiten und kommunizieren, grundlegend.

Parallel dazu entwickelten sich Unix-Varianten weiter und später wurde Linux zu einer wichtige Alternative, insbesondere im Server- und Wissenschaftsbereich. Heute sind Linux-Distributionen (wie Fedora oder Debian) und Linux-Derivate (wie z.B. Android) die dominierenden Betriebssysteme in nahezu allen technischen Bereichen. Die Entwicklung von Unix und seinen Derivaten hatte einen tiefgreifenden Einfluss auf die Betriebssystementwicklung und legte den Grundstein für viele moderne Konzepte wie Multitasking, Multiuser-Unterstützung und netzwerkbasierte Dienste.

### Fünfte Generation (seit 1990): Mobile Geräte und Ubiquitous Computing

Die aktuelle Generation ist durch eine Diversifizierung der Computersysteme und Betriebssysteme gekennzeichnet. Neben traditionellen PCs gewannen High-Performance-Computing (HPC) Systeme an Bedeutung, die komplexe wissenschaftliche Berechnungen und Simulationen ermöglichen.

Mobile Geräte wie Smartphones und Tablets führten zur Entwicklung spezialisierter mobiler Betriebssysteme wie Android (auf Basis von Linux) und iOS (vermutlich auf Basis einer Unix-Variante). Diese Systeme mussten neue Herausforderungen bewältigen, wie effizientes Energiemanagement, Touch-Interfaces und ständige Netzwerkverbindungen.

Das Konzept des Ubiquitous Computing (etwa „Allgegenwärtige Datenverarbeitung“) führte zu einer Vielzahl von eingebetteten Systemen und IoT-Geräten mit spezialisierten Betriebssystemen. Diese Systeme finden sich in alltäglichen Gegenständen wie Haushaltsgeräten, Autos und Wearables und erfordern oft Echtzeitfähigkeiten und minimalen Ressourcenverbrauch.

Cloud Computing und verteilte Systeme stellen neue Anforderungen an moderne Betriebssysteme. Sie müssen in der Lage sein, Ressourcen über Netzwerke hinweg zu verwalten, Virtualisierung zu unterstützen und höchste Sicherheitsstandards zu gewährleisten. Die damit einhergehende Zunahme an Komplexität führte (und führt) zu vielen neuen Klassen an Sicherheitsproblemen (vgl. [Kapitel 7: Sicherheitsaspekte](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

Diese historische Entwicklung zeigt, wie Betriebssysteme sich von einfachen Programmen zur Steuerung von Großrechnern zu komplexen, vielseitigen Softwaresystemen entwickelt haben, die eine breite Palette von Geräten und Anwendungsfällen unterstützen.

[^fn1]: https://de.wikipedia.org/wiki/Zuse_Z3
[^fn2]: https://de.wikipedia.org/wiki/ENIAC