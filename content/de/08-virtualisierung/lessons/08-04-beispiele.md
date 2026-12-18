---
title: Beispiele für Virtualisierungslösungen
chapter: 08-virtualisierung
lesson: 08-04-beispiele
order: 4
---
### Oracle VirtualBox

Oracle VirtualBox ist ein Typ-2-Hypervisor, der ursprünglich nur x86-Virtualisierung mit Host-Unterstützung bot, seit Version 7.1 jedoch auch für MacOS/ARM-Hosts verfügbar ist. VirtualBox bietet multiple virtuelle Netzwerkkonfigurationen (NAT, Bridged, Host-only, Internal) und 3D-Beschleunigung via Guest Additions für populäre Gäste.

### QEMU

QEMU ist ein freier Emulator und Virtualisierer mit dynamischer Binary Translation. Er unterstützt eine Vielzahl von Architekturen, darunter ARM (32-bit und 64-bit), Raspberry Pi, MIPS, x86/x86_64 und SPARC. QEMU kann Betriebssysteme für verschiedene Architekturen ausführen und unterstützt Kernel-Mode Debugging mit EXDI.

### Linux Containers (LXC)

Linux Containers[^fn1] (LXC) sind eine leichtgewichtige Möglichkeit auf einem Linux-System mehrere Systemumgebungen bereitzustellen, die von einander isoliert sich den Linux-Kernel des Host-Systems teilen können. LXC besteht aus einer Reihe von Tools und Bibliotheken und nutzt Kernel Namespaces, AppArmor/SELinux, chroots sowie cgroups, um separierte Systemumgebungen bereitzustellen.

Die Container nutzen zwar den Kernel des Host-Systems, können damit auch auf die Hardware des Hosts zugreifen, müssen aber nicht die gleiche Linux-Distribution verwenden. Es ist denkbar auf einen Debian-Host mehrere RedHat-Linux-LXCs laufen zu lassen, sofern alle mit der Kernel-Version des Hosts zusammenarbeiten.

LXC ist Bestandteil aller gängigen Linux-Distributionen und kommt in der Regel mit einer Reihe von Templates, mit denen sich LXC mit unterschiedlichen Linux-Distributionen erzeugen lassen.

:::try{title="LXC erstellen und starten"}
Sofern die LXC-Tools installiert sind, lassen sich LXC leicht erstellen und verwenden.

Erstellen eines Containers mit dem wenig sinnvollen Namen `test`, wobei die Distribution aus einer Liste ausgewählt werden kann (`-P` kann auch weggelassen werden):
`# lxc-create -n test -t download -P /pfad/zum/containerlager`

Starten des Containers:
`# lxc-start -n test -P /pfad/zum/containerlager`

Stoppen des Containers:
`# lxc-stop -n test -P /pfad/zum/containerlager`

Üblicherweise wird für den Container kein root-Passwort vergeben. Wir können vom Host-System uns an eine Root-Shell des Containers anhängen:
`host# lxc-attach -n test`
`test#`

Wenn wir wissen möchte, welche LXC auf dem Host verfügbar sind und welchen Status sie haben, können wir `lxc-ls -f` verwenden.
:::

### FreeBSD Jails

FreeBSD Jails sind eine Erweiterung von chroot, einem Systemaufruf zum Ändern des Root-Verzeichnisses eines Prozesses und aller Kindprozesse. Dies ermöglicht es, einem Prozess ein eigenes System vorzugaukeln. BSD-Unixe verhindern, dass ein Prozess die chroot-Umgebung verlassen kann, was ein Gefängnis für Prozesse schafft.

[^fn1]: [https://linuxcontainers.org](https://linuxcontainers.org)

:::quiz{src="08-04-beispiele.quiz.json"}:::
