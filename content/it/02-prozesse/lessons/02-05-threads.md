---
title: Thread
chapter: 02-prozesse
lesson: 02-05-threads
order: 5
machine_translated: true
---
I thread, denominati anche «processi leggeri», rappresentano un'ulteriore astrazione nei sistemi operativi moderni. Un thread può essere definito come un sottoprocesso indipendente che si svolge all'interno di un normale processo (programma). A differenza dei processi completi, tutti i thread di un processo condividono lo stesso spazio di indirizzi, il che consente loro di accedere a variabili e risorse comuni. Ogni thread dispone di un proprio contatore di programma, stack e informazioni di stato, il che viene denominato un proprio «filo di esecuzione» (da qui anche il termine *thread*).

### Differenze tra processi e thread

I thread rispetto ai processi offrono alcuni vantaggi:

- Programmazione semplificata di azioni parallele all'interno di un'applicazione: in molti linguaggi di programmazione è più semplice avviare nuovi thread all'interno del processo e collaborare con essi (ad esempio la classe `Thread` in Java).
- Collaborazione efficiente tramite la memoria condivisa del processo: poiché tutti i thread condividono lo spazio di indirizzi del processo superiore, ad esempio è possibile utilizzare variabili in comune. Anche se in questo caso è necessario impiegare strutture di sincronizzazione, questo tipo di cooperazione è più efficiente per molti problemi rispetto al livello dei processi (ad es. tramite pipe).
- Esecuzione accelerata di azioni parallele grazie a una creazione e terminazione dei thread più rapide rispetto ai processi: poiché nella creazione dei thread devono essere riservate meno aree di memoria (solo lo stack), la creazione dei thread è spesso più veloce rispetto a quella di nuovi processi.
- Passaggio più rapido tra i thread di un processo rispetto al passaggio tra processi diversi: il cambio di contesto tra i thread di un processo avviene in modo leggermente più veloce, poiché nel processore in fondo devono essere cambiati solo il contatore di programma, lo stack pointer e gli altri registri.

Sebbene thread e processi rappresentino entrambi unità di esecuzione, ci sono ancora questi aspetti da considerare:

- Utilizzo delle risorse: un processo è un contenitore di risorse e può contenere più thread. I thread all'interno di un processo condividono queste risorse, incluso lo spazio di indirizzi, i file aperti e le risorse di sistema.
- Isolamento: i processi offrono un isolamento più forte, poiché un errore in un processo di regola non influenza direttamente altri processi. Nei thread un errore in un thread può compromettere l'intero processo.

Una analogia utile per chiarire il rapporto tra processi e thread è il confronto con una casa (processo) e i suoi abitanti (thread). La casa mette a disposizione gli impianti (risorse) per i suoi abitanti, mentre gli abitanti li utilizzano in comune e agiscono all'interno della casa.

:::quiz{src="02-05-threads.quiz.json"}:::