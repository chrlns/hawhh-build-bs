---
title: Voorbeelden van virtualisatieoplossingen
chapter: 08-virtualisierung
lesson: 08-04-beispiele
order: 4
machine_translated: true
---
### Oracle VirtualBox

Oracle VirtualBox is een type-2-hypervisor die oorspronkelijk alleen x86-virtualisatie met hostondersteuning bood, maar sinds versie 7.1 ook beschikbaar is voor MacOS/ARM-hosts. VirtualBox biedt meerdere virtuele netwerkconfiguraties (NAT, Bridged, Host-only, Internal) en 3D-versnelling via Guest Additions voor populaire gasten.

### QEMU

QEMU is een vrije emulator en virtualiseerder met dynamische Binary Translation. Hij ondersteunt een verscheidenheid aan architecturen, waaronder ARM (32-bit en 64-bit), Raspberry Pi, MIPS, x86/x86_64 en SPARC. QEMU kan besturingssystemen voor verschillende architecturen uitvoeren en ondersteunt kernel-modus debugging met EXDI.

### Linux Containers (LXC)

Linux Containers[^fn1] (LXC) zijn een lichtgewicht manier om op een Linux-systeem meerdere systeemomgevingen beschikbaar te stellen die van elkaar geïsoleerd zijn en de Linux-kern van het hostsysteem kunnen delen. LXC bestaat uit een reeks tools en bibliotheken en maakt gebruik van kernel namespaces, AppArmor/SELinux, chroots alsook cgroups om gescheiden systeemomgevingen beschikbaar te stellen.

De containers gebruiken weliswaar de kern van het hostsysteem en kunnen daarmee ook toegang tot de hardware van de host, maar ze moeten niet dezelfde Linux-distributie gebruiken. Het is denkbaar om op een Debian-host meerdere RedHat-Linux-LXC's te laten draaien, mits alle samenwerken met de kernelversie van de host.

LXC is onderdeel van alle gangbare Linux-distributies en komt doorgaans met een reeks templates waarmee LXC met verschillende Linux-distributies aangemaakt kan worden.

:::try{title="LXC aanmaken en starten"}
Indien de LXC-tools geïnstalleerd zijn, kun je LXC eenvoudig aanmaken en gebruiken.

Het aanmaken van een container met de weinig zinvolle naam `test`, waarbij de distributie uit een lijst gekozen kan worden (`-P` kan ook weggelaten worden):
`# lxc-create -n test -t download -P /pfad/zum/containerlager`

Het starten van de container:
`# lxc-start -n test -P /pfad/zum/containerlager`

Het stoppen van de container:
`# lxc-stop -n test -P /pfad/zum/containerlager`

Doorgaans wordt er geen root-wachtwoord voor de container ingesteld. We kunnen ons vanaf het hostsysteem vastkoppelen aan een root-shell van de container:
`host# lxc-attach -n test`
`test#`

Als we willen weten welke LXC's op de host beschikbaar zijn en welke status ze hebben, kunnen we `lxc-ls -f` gebruiken.
:::

### FreeBSD Jails

FreeBSD Jails zijn een uitbreiding van chroot, een systeemoproep om de rootmap van een proces en al zijn kindprocessen te wijzigen. Dit maakt het mogelijk om een proces een eigen systeem voor te spiegelen. BSD-Unixen voorkomen dat een proces de chroot-omgeving kan verlaten, wat een gevangenis voor processen schept.

[^fn1]: [https://linuxcontainers.org](https://linuxcontainers.org)

:::quiz{src="08-04-beispiele.quiz.json"}:::