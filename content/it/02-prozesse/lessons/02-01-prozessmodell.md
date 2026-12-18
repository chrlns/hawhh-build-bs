---
title: Modello del processo
chapter: 02-prozesse
lesson: 02-01-prozessmodell
order: 1
machine_translated: true
---
## Panoramica

I processi sono un concetto fondamentale nei sistemi operativi moderni e costituiscono la base per l'esecuzione dei programmi, che è in ultima analisi il compito principale dei sistemi informatici.

Cominciamo con una considerazione del modello del processo, che rappresenta l'astrazione di un programma in esecuzione. Successivamente esaminiamo i vari stati che un processo può attraversare durante il suo ciclo di vita, nonché i meccanismi per la creazione dei processi.

L'attenzione è concentrata sul concetto di thread, che come processi leggeri consentono una parallelizzazione efficiente all'interno di un processo.

Viene trattato anche l'implementazione dei processi e dei thread nei vari sistemi operativi, in particolare in Unix/Linux e Windows. Ciò ci offre uno sguardo agli aspetti pratici della gestione dei processi nei sistemi reali.

Infine ci dedichiamo al tema della pianificazione (scheduling) dei processi. Presenteremo vari algoritmi di scheduling e valuteremo la loro idoneità per diversi scenari. Un'attenzione particolare è riservata al Completely Fair Scheduler (CFS), che viene utilizzato nei sistemi Linux moderni.

### Il processo come astrazione

Un processo rappresenta un'astrazione nei sistemi operativi moderni. Può essere definito come un programma in esecuzione, ovvero un'istanza attiva di un programma che gira su un computer. Un programma può quindi essere attivo in più processi. Più in generale, un processo è un'unità a cui può essere assegnata tempo di processore e che viene eseguita dal processore.

Questa unità di attività si può caratterizzare attraverso diverse componenti:

- un filo di esecuzione, rappresentato dal contatore di programma (Program Counter), che fa riferimento all'istruzione attualmente (o successivamente) in esecuzione,
- uno stato, che deriva dai contenuti dei registri del processore e da varie tabelle di sistema,
- nonché risorse assegnate come tempo di CPU, memoria principale e file aperti (risorse).

L'astrazione del processo consente al sistema operativo di eseguire più programmi in modo quasi parallelo, suddividendo dinamicamente le risorse disponibili (in particolare la CPU) tra i processi attivi. Questa è la base per il concetto di multiprogrammazione.

:::quiz{src="02-01-prozessmodell.quiz.json"}:::