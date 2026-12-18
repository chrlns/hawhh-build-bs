---
title: Tipi di virtualizzazione
chapter: 08-virtualisierung
lesson: 08-02-typen
order: 2
machine_translated: true
---
### Hypervisor di tipo 0

Un hypervisor di tipo 0 è un'implementazione basata su hardware, incorporata direttamente nel firmware e non realizzata come software. Questo tipo di hypervisor consente di suddividere un sistema in più sistemi virtuali con CPU dedicate, memoria di lavoro separata e dispositivi I/O propri.

### Hypervisor di tipo 1

Un hypervisor di tipo 1 funziona direttamente sull'hardware in modalità kernel e implementa driver propri. Offre pianificazione (scheduling) della CPU, gestione della memoria e gestione I/O e consente l'esecuzione di più sistemi guest, che non notano di essere virtualizzati.

### Hypervisor di tipo 2

Un hypervisor di tipo 2 funziona come processo applicativo sul sistema operativo host. Sia il sistema operativo host sia quello guest non sanno che sta avvenendo una virtualizzazione. Questo tipo di hypervisor tende ad avere una prestazione complessiva peggiore rispetto agli hypervisor di tipo 0 o di tipo 1 e necessita di privilegi amministrativi per utilizzare le funzioni di assistenza hardware.

:::image{src="../media/vmm-typen.svg" alt="Confronto tra stack: tipo 1 (bare metal) con hypervisor direttamente sull'hardware, tipo 2 (hostato) con hypervisor come applicazione sopra il sistema operativo host" caption="Hypervisor di tipo 1 (bare metal) e di tipo 2 (hostato) a confronto"}:::

### Paravirtualizzazione

La paravirtualizzazione presenta ai sistemi guest un sistema hardware simile, ma non identico. I sistemi guest devono essere adattati appositamente per funzionare su hardware virtuale. Questo metodo utilizza astrazioni di dispositivi semplici ed efficienti e buffer di memoria condivisi tra guest e VMM.

### Programming-Environment Virtualization

Linguaggi di programmazione come Java vengono progettati in modo da funzionare in un ambiente virtuale su misura. La Java Virtual Machine (JVM) offre metodi specifici per la gestione della sicurezza e della memoria e consente l'esecuzione di programmi indipendente dalla piattaforma.

### Emulazione

L'emulazione è un metodo per eseguire programmi su un'architettura hardware diversa da quella originalmente prevista. Ogni istruzione del sistema guest viene tradotta nel linguaggio dell'hardware di destinazione. Questo metodo è lento e può essere circa 10 volte più lento dell'esecuzione nativa.

### Application Container

I container sono un metodo per isolare applicazioni all'interno di un sistema host. Sono più leggeri di altri metodi di virtualizzazione e richiedono meno risorse di sistema. I container possono essere avviati e terminati rapidamente, in modo simile ai processi. Esempi sono FreeBSD Jails, Solaris Zones e Linux LXC.

Soluzioni di container simili ma ancora più leggere, come Docker o Podman, utilizzano metodi di virtualizzazione simili e permettono, ad esempio, di isolare in modo efficace dal sistema host servizi di rete come i web server.

:::quiz{src="08-02-typen.quiz.json"}:::