---
title: Layout tipico di un processo nella memoria principale
chapter: 02-prozesse
lesson: 02-02-typisches-prozesslayout-im-hauptspeicher
order: 2
machine_translated: true
---
### Layout tipico di un processo nella memoria principale

A ogni processo viene assegnato uno spazio di indirizzi nella memoria principale. Tipicamente si tratta di uno *spazio di indirizzi virtuale* (vedere la sezione Memoria virtuale), che prevede per ogni processo un spazio di indirizzi proprio e completo. Il layout di un processo nella memoria principale segue solitamente una certa struttura, che comprende vari segmenti.

Questa segmentazione serve a una gestione efficiente della memoria del processo e supporta concetti importanti come la protezione dei dati e l'isolamento della memoria tra processi diversi. Torneremo sulla gestione della memoria nel capitolo Gestione della memoria in modo più approfondito.

Un layout tipico di un processo è composto dai seguenti segmenti:

- Codice programma (segmento Text/Code): contiene le istruzioni eseguibili del programma, in sola lettura, ma memoria eseguibile
- Dati (segmento Data): contiene variabili globali e dati statici, inizializzati e non inizializzati (segmento BSS)
- Heap (segmento Heap): area per memoria allocata dinamicamente a runtime (`malloc()` e `free()`)
- Stack (segmento Stack): memorizza variabili locali, parametri di chiamata e di funzione e indirizzi di ritorno, nonché argomenti del programma e variabili di ambiente
- Memory-mapped Regions: aree in cui, ad esempio, possono essere mappati file di grandi dimensioni o funzioni di librerie

L'area del codice programma è in genere in sola lettura, mentre gli altri segmenti sono sia leggibili che scrivibili. Inoltre, a seconda dell'architettura del processore, i segmenti possono essere contrassegnati come eseguibili o non eseguibili. Ciò può aumentare la sicurezza, poiché, ad esempio, il codice introdotto nello stack non può essere eseguito (vedere il capitolo [Aspetti di sicurezza](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

In alcune architetture l'heap cresce da indirizzi bassi verso indirizzi alti, mentre lo stack cresce in direzione opposta (vedere la figura Layout tipico della memoria per programmi C).

:::image{src="../media/prozesslayout.svg" alt="Layout semplificato di un processo: stack in alto, heap, dati, codice programma in basso" caption="Immagine panoramica semplificata del layout del processo"}:::

:::image{src="images/Memory-Layout-of-C-Program.png" alt="Layout tipico della memoria per programmi C (fonte: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)" caption="Layout tipico della memoria per programmi C (fonte: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)"}:::

### Implementazione dei processi: tabella dei processi / blocco di controllo del processo (PCB)

La gestione dei processi da parte del sistema operativo avviene mediante strutture dati speciali, in particolare la tabella dei processi e il blocco di controllo del processo (PCB). La tabella dei processi contiene per ogni processo attivo una voce che fa riferimento al PCB corrispondente. Il blocco di controllo del processo è una struttura dati complessa, che memorizza tutte le informazioni rilevanti su un processo.

In un sistema Unix tipico, il PCB contiene, tra l'altro, i seguenti campi:

- ID del processo (PID), PID del processo genitore (PPID), ID utente (UID), ID gruppo (GID)
- Stato del processo (Running, Ready, Blocked, ecc.) e priorità
- Gestione della memoria (puntatori ai segmenti di testo, dati, stack, Page Tables)
- Gestione dei file (File Descriptor Table, directory di lavoro, directory root)
- Informazioni di contesto (contenuti dei registri dall'ultimo cambio di contesto, contatore di programma, stack pointer, stato FPU)
- Informazioni di pianificazione (quantum di tempo, ultimo orario di esecuzione, tempo di CPU)
- Gestione dei segnali (maschere dei segnali, segnali in sospeso)
- ID del gruppo di processi
- Informazioni di contabilità (tempo di CPU, tempo reale, tempi dei processi figli)

:::quiz{src="02-02-typisches-prozesslayout-im-hauptspeicher.quiz.json"}:::