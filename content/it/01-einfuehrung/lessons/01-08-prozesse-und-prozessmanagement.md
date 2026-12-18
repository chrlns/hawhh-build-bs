---
title: Processi e gestione dei processi
chapter: 01-einfuehrung
lesson: 01-08-prozesse-und-prozessmanagement
order: 8
machine_translated: true
---
### Processi e gestione dei processi

I processi sono unità di esecuzione in un sistema operativo. Un *processo* è essenzialmente un programma caricato nella memoria ed eseguibile. Ogni processo ha il proprio spazio di indirizzamento e può avviare altri processi, il che porta a una struttura ad albero di processi.

La *gestione dei processi* è uno dei compiti principali del sistema operativo. Esso comprende la creazione, la pianificazione e la terminazione dei processi nonché l'assegnazione di risorse. I processi possono comunicare con il kernel tramite chiamate di sistema e interagire tra loro attraverso vari meccanismi di comunicazione tra processi (IPC).

Un aspetto importante della gestione dei processi è lo *scheduling*, con cui si decide quale processo riceve tempo CPU e quando. I sistemi operativi moderni utilizzano algoritmi di pianificazione complessi per garantire un uso equo ed efficiente delle risorse CPU.

### File system

I file system sono un concetto centrale nei sistemi operativi. Essi organizzano e gestiscono i dati su supporti di memorizzazione nella forma di file e directory. Nei sistemi simili a Unix viene utilizzato il concetto «tutto è un file», cioè anche le componenti hardware vengono rappresentate come file (file di dispositivo) e possono in molti casi essere lette e scritte come tali.

I file system utilizzano una struttura gerarchica, in cui i file sono organizzati in directory. Ogni processo ha una directory di lavoro all'interno dell'albero delle directory di un file system. La directory di lavoro può essere modificata tramite chiamate di sistema. I file system offrono astrazioni come file e directory, indipendentemente dall'hardware sottostante, e implementano il controllo degli accessi e meccanismi di sicurezza.

I sistemi operativi moderni supportano spesso più tipi di file system, dove molti sistemi operativi possiedono il proprio file system standard. Windows utilizza ad esempio NTFS, Linux spesso ext4 e FreeBSD si basa sul moderno file system ZFS. Molti file system sono internamente strutturati in modo simile e utilizzano concetti omogenei come, ad es., il journaling, in cui le scritture vengono inizialmente registrate in una sorta di protocollo, così che in caso di blackout l'integrità del file system possa essere ripristinata più rapidamente.

### Chiamate di sistema

Le chiamate di sistema (syscall) sono l'interfaccia tra i programmi applicativi e il sistema operativo. Esse consentono un accesso controllato alle risorse di sistema e costituiscono un confine di sicurezza critico tra modalità utente e modalità kernel.

Le chiamate di sistema tipiche comprendono operazioni come la lettura e la scrittura di file, la creazione e la terminazione di processi nonché la gestione della memoria. POSIX definisce un'interfaccia standardizzata per le chiamate di sistema nei sistemi simili a Unix, mentre Windows mette a disposizione l'API Win32 come interfaccia verso le funzioni di sistema.

:::info{title="Chiamate di sistema"}
L'implementazione delle chiamate di sistema varia a seconda dell'architettura. Ad esempio, sulle CPU x86/amd64 le chiamate di sistema vengono spesso attivate da istruzioni speciali come `int 0x80` o `syscall`. Questi meccanismi consentono il passaggio sicuro dalla modalità utente alla modalità kernel, dove viene eseguita la funzione di sistema vera e propria.
:::

:::quiz{src="01-08-prozesse-und-prozessmanagement.quiz.json"}:::