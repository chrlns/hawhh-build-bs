---
title: Esempi di soluzioni di virtualizzazione
chapter: 08-virtualisierung
lesson: 08-04-beispiele
order: 4
machine_translated: true
---
### Oracle VirtualBox

Oracle VirtualBox è un hypervisor di tipo 2 che inizialmente offriva solo la virtualizzazione x86 con supporto dell'host, ma dalla versione 7.1 è disponibile anche per host MacOS/ARM. VirtualBox offre più configurazioni di rete virtuale (NAT, Bridged, Host-only, Internal) e accelerazione 3D tramite Guest Additions per i guest più popolari.

### QEMU

QEMU è un emulatore e virtualizzatore libero con traduzioni binarie dinamiche (dynamic binary translation). Supporta una vasta gamma di architetture, tra cui ARM (32 bit e 64 bit), Raspberry Pi, MIPS, x86/x86_64 e SPARC. QEMU può eseguire sistemi operativi per architetture diverse e supporta il debug in modalità kernel con EXDI.

### Linux Containers (LXC)

I Linux Containers[^fn1] (LXC) sono un modo leggero per fornire, su un sistema Linux, più ambienti di sistema isolati tra loro, che possono condividere il kernel Linux del sistema host. LXC è composto da una serie di strumenti e librerie e utilizza i kernel namespace, AppArmor/SELinux, i chroot e le cgroups per fornire ambienti di sistema separati.

Sebbene i container utilizzino il kernel del sistema host e possano quindi accedere anche all'hardware dell'host, non è necessario che utilizzino la stessa distribuzione Linux. È pensabile far funzionare su un host Debian più LXC di RedHat Linux, purché tutti siano compatibili con la versione del kernel dell'host.

LXC fa parte di tutte le comuni distribuzioni Linux e di norma è fornito con una serie di template, con cui è possibile creare LXC con diverse distribuzioni Linux.

:::try{title="Creare e avviare un LXC"}
Se gli strumenti LXC sono installati, è possibile creare e utilizzare LXC facilmente.

Creazione di un container con il poco sensato nome `test`, dove la distribuzione può essere selezionata da un elenco (`-P` può anche essere omesso):
`# lxc-create -n test -t download -P /pfad/zum/containerlager`

Avvio del container:
`# lxc-start -n test -P /pfad/zum/containerlager`

Arresto del container:
`# lxc-stop -n test -P /pfad/zum/containerlager`

Di norma per il container non viene assegnata alcuna password di root. Possiamo collegarci dal sistema host a una shell root del container:
`host# lxc-attach -n test`
`test#`

Se vogliamo sapere quali LXC sono disponibili sull'host e quale stato hanno, possiamo usare `lxc-ls -f`.
:::

### FreeBSD Jails

Le FreeBSD Jails sono un'estensione di chroot, una chiamata di sistema per modificare la directory root di un processo e di tutti i suoi processi figli. Ciò consente di far credere a un processo di disporre di un sistema proprio. I BSD-Unix impediscono a un processo di lasciare l'ambiente chroot, il che crea una prigione per i processi.

[^fn1]: [https://linuxcontainers.org](https://linuxcontainers.org)

:::quiz{src="08-04-beispiele.quiz.json"}:::