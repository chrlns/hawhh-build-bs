---
title: Typen von Virtualisierung
chapter: 08-virtualisierung
lesson: 08-02-typen
order: 2
---
### Typ-0 Hypervisor

Ein Typ-0 Hypervisor ist eine hardware-basierte Implementierung, die direkt in der Firmware eingebettet ist und nicht als Software realisiert wird. Diese Art von Hypervisor ermöglicht die Aufteilung eines Systems in mehrere virtuelle Systeme mit dedizierten CPUs, separatem Arbeitsspeicher und eigenen I/O-Geräten.

### Typ-1 Hypervisor

Ein Typ-1 Hypervisor läuft direkt auf der Hardware im Kernel-Modus und implementiert eigene Gerätetreiber. Er bietet CPU-Scheduling, Speichermanagement und I/O-Management und ermöglicht die Ausführung mehrerer Gastbetriebssysteme, die nicht merken, dass sie virtualisiert sind.

### Typ-2 Hypervisor

Ein Typ-2 Hypervisor läuft als Anwendungsprozess auf dem Host-Betriebssystem. Sowohl das Host- als auch das Gast-Betriebssystem wissen nicht, dass Virtualisierung stattfindet. Diese Art von Hypervisor hat tendenziell eine schlechtere Gesamtleistung im Vergleich zu Typ-0 oder Typ-1-Hypervisoren und benötigt administrative Privilegien, um Hardware-Assistenzfunktionen zu nutzen.

:::image{src="../media/vmm-typen.svg" alt="Stack-Vergleich: Typ 1 (Bare Metal) mit Hypervisor direkt auf der Hardware, Typ 2 (gehostet) mit Hypervisor als Anwendung über dem Host-Betriebssystem" caption="Typ-1- (bare metal) und Typ-2-Hypervisor (gehostet) im Vergleich"}:::

### Paravirtualisierung

Paravirtualisierung präsentiert Gast-Betriebssystemen ein ähnliches, aber nicht identisches Hardwaresystem. Gast-Betriebssysteme müssen speziell angepasst werden, um auf virtueller Hardware zu laufen. Diese Methode nutzt einfache, effiziente Geräteabstraktionen und geteilte Speicherpuffer zwischen Gast und VMM.

### Programming-Environment Virtualization

Programmiersprachen wie Java werden so gestaltet, dass sie in einer maßgeschneiderten virtuellen Umgebung laufen. Die Java Virtual Machine (JVM) bietet spezifische Methoden für Sicherheitsmanagement und Speicherverwaltung und ermöglicht plattformunabhängige Ausführung von Programmen.

### Emulation

Emulation ist eine Methode zur Ausführung von Programmen auf einer anderen Hardware-Architektur als ursprünglich vorgesehen. Jede Anweisung des Gastsystems wird in die Sprache der Zielhardware übersetzt. Diese Methode ist langsam und kann ca. 10-mal langsamer sein als native Ausführung.

### Application Container

Container sind eine Methode zur Isolierung von Anwendungen innerhalb eines Host-Systems. Sie sind leichtgewichtiger als andere Virtualisierungsmethoden und benötigen weniger Systemressourcen. Container können schnell gestartet und beendet werden, ähnlich wie Prozesse. Beispiele sind FreeBSD Jails, Solaris Zones und Linux LXC.

Ähnliche, noch leichtgewichtigere Containerlösungen wie Docker oder Podman nutzen ähnliche Virtualisierungsmethoden und erlauben es bspw. Netzwerkdienste wie Webserver effektiv vom Hostsystem abzuschirmen.

:::quiz{src="08-02-typen.quiz.json"}:::
