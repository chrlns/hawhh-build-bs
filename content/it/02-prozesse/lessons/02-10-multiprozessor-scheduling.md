---
title: Scheduling multiprocessore
chapter: 02-prozesse
lesson: 02-10-multiprozessor-scheduling
order: 10
machine_translated: true
---
Gli algoritmi di scheduling finora considerati hanno presupposto che la CPU sia una singola risorsa, che è o occupata o meno occupata. Tuttavia questo di norma non corrisponde alla realtà, poiché ormai anche i microcontrollori sono dotati di più core CPU. Nel caso più semplice si tratta di due o più core CPU dello stesso tipo, quindi la risorsa CPU viene replicata. Lo scheduler deve quindi ora distribuire i processi pronti all'esecuzione su più core in modo che questi siano caricati in modo uniforme. Eventualmente i processi in esecuzione devono anche essere spostati su un altro core. A tal fine lo scheduler deve tenere conto anche dell'efficienza delle cache del processore, che spostandosi su un altro core potrebbero diventare non valide. Inoltre deve essere considerato il consumo di energia (importante in particolare per i dispositivi mobili) e il calore residuo, poiché quest'ultimo è sempre più spesso il fattore limitante delle prestazioni nei sistemi informatici.

Le CPU più complesse per sistemi desktop o dispositivi mobili dispongono di più tipi di core CPU, ad esempio core più deboli che richiedono poca energia e core potenti per le richieste di prestazioni massime. Riuscire a soddisfare le diverse richieste su core CPU eterogenei è quindi davvero una sfida.

### Multiprocessing simmetrico (SMP)

*[in lavorazione]*

### Time-sharing con code di attesa a priorità condivise

Con questo approccio il sistema utilizza un'unica Ready-Queue condivisa con code di attesa a priorità per tutte le CPU disponibili. Non appena una CPU diventa libera, le viene assegnato il processo (o thread) con la priorità più alta dalla coda condivisa.

Questo metodo offre il vantaggio di un'implementazione semplice e di una buona distribuzione del carico, poiché tutte le CPU possono accedere con gli stessi diritti all'insieme complessivo dei processi disponibili. Tuttavia può portare a problemi se i processi cambiano frequentemente tra CPU diverse, il che può compromettere l'efficienza della cache. Anche nei sistemi con core CPU eterogenei una coda condivisa è sfavorevole.

### Time-sharing con code di attesa a priorità proprie

A differenza dell'approccio precedente, con questo metodo ogni CPU dispone delle proprie code di attesa a priorità. Alla creazione, un processo (o thread) viene inizialmente assegnato a una determinata CPU, tipicamente a quella con la coda di attesa più breve.

Un vantaggio essenziale di questo approccio è la migliorata affinità con la cache, poiché i processi vengono di regola eseguiti sulla stessa CPU e possono quindi beneficiare di dati già presenti nella cache. Per garantire un carico uniforme, a una CPU è concesso di «rubare» processi da altre CPU (Work Stealing), se le proprie code di attesa sono completamente vuote.