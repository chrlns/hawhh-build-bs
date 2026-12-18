---
title: Fondamenti
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
machine_translated: true
---
## Panoramica

La gestione efficiente della memoria principale, quale risorsa più importante accanto al processore, è un compito importante di un sistema operativo. In questo capitolo ci occuperemo in modo approfondito dei concetti e delle tecniche della gestione della memoria nei sistemi operativi moderni.

Iniziamo con i requisiti fondamentali della gestione della memoria principale e esaminiamo diversi metodi di calcolo degli indirizzi. A questo proposito vedremo come si sono evoluti i concetti di indirizzi logici e fisici e quale ruolo svolga la Memory Management Unit (MMU) nella traduzione degli indirizzi.

Un aspetto centrale del capitolo è il concetto di memoria virtuale, che consente di eseguire programmi più grandi della memoria principale fisica disponibile. Esamineremo in dettaglio il metodo del paging, incluso il funzionamento delle tabelle delle pagine e del Translation Lookaside Buffer (TLB).

Attenzione particolare sarà dedicata alle diverse strategie per la gestione della memoria virtuale, in particolare alle strategie di sostituzione e di assegnazione della memoria. Discuteremo come queste strategie influenzano le prestazioni del sistema e come si possono evitare fenomeni come il thrashing.

Infine, daremo uno sguardo all'implementazione pratica della gestione della memoria nei sistemi operativi più diffusi come Unix e Windows.

### Thrashing

Il thrashing è una condizione in cui un sistema trascorre la maggior parte del proprio tempo solo a espellere e rileggere pagine, invece di svolgere lavoro utile. Esso sorge quando i volumi di lavoro combinati (Working Sets) di tutti i processi attivi superano la memoria principale fisica: gli errori di pagina (page fault) aumentano, il sistema continua a espellere, gli errori di pagina aumentano di nuovo — un circolo vizioso. Sintomi tipici sono un'elevata taxa di swap unita a un basso carico della CPU. Le contromisure sono il Load Controlling (riduzione dei processi attivi, ad esempio tramite sospensione) nonché il modello Working-Set e il modello Page-Fault-Frequency, in cui si osserva la taxa di errori di pagina e l'assegnazione della memoria viene adattata ad essa.

### Requisiti della gestione della memoria principale

La gestione della memoria principale nei sistemi operativi moderni deve soddisfare vari requisiti centrali. Un compito essenziale è l'assegnazione e il rilascio automatici della memoria principale per i processi. Ciò solleva il programmatore dalla gestione manuale della memoria e aumenta l'efficienza dell'uso della memoria. Un altro requisito importante è la spostabilità (relocazione) del codice del programma nella memoria principale. Ciò consente un uso flessibile della memoria disponibile, ma richiede però un calcolo dinamico degli indirizzi a runtime.

Anche l'incapsulamento di ogni processo mediante spazi di indirizzi separati è essenziale per garantire la protezione e il controllo degli accessi. In questo modo si impedisce ai processi di accedere abusivamente all'area di memoria di altri processi. Infine, la gestione della memoria principale deve anche supportare l'espulsione (swapping) automatica dei processi. Ciò consente di mantenere nel sistema più processi contemporaneamente di quanta memoria principale fisica sia disponibile.

:::quiz{src="04-01-grundlagen.quiz.json"}:::