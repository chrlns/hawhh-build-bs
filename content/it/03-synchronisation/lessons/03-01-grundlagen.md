---
title: Introduzione e fondamenti
chapter: 03-synchronisation
lesson: 03-01-grundlagen
order: 1
machine_translated: true
---
## Panoramica

Nei moderni sistemi operativi molti processi vengono eseguiti contemporaneamente e competono per risorse comuni. Questa concorrenza porta con sé notevoli sfide: come può essere regolamentato l'accesso a risorse condivise? Come si possono evitare i problemi che possono derivare da accessi simultanei? E cosa si deve fare, se pur insorgono conflitti?

Questo capitolo tratta i concetti e i meccanismi fondamentali per la sincronizzazione di processi e thread, nonché il problema degli stallo (deadlock). Iniziamo con un'introduzione alla problematica e consideriamo concetti di base come le sezioni critiche e le race conditions. Successivamente esaminiamo diversi approcci alla soluzione, a partire da tecniche semplici come l'attesa attiva fino ad arrivare a concetti avanzati come semafori, barriere e monitor.

Un focus particolare è posto sulla realizzazione pratica di questi concetti nei sistemi operativi reali. Considereremo sia i meccanismi di sincronizzazione dei sistemi basati su UNIX sia quelli di Windows. Approfondiremo implementazioni specifiche come i segnali, le pipe, la memoria condivisa (shared memory) e le code di messaggi (message queues).

Infine ci dedicheremo al tema dei deadlock. Esamineremo come si verificano gli stallo, quali condizioni devono essere soddisfatte e quali strategie esistono per impedire, evitare o risolvere i deadlock.

Nei moderni sistemi operativi, la gestione dei processi e dei thread concorrenti è una sfida centrale. La necessità di sincronizzazione deriva dal fatto che più processi o thread devono contemporaneamente competere per risorse comuni oppure collaborare in modo coordinato. Ciò porta a scenari complessi, in cui è necessario garantire la sequenza corretta delle operazioni e l'accesso esclusivo ai dati condivisi.

I principali problemi affrontati dai meccanismi di sincronizzazione sono:

- Mutua esclusione (mutual exclusion): garantire che a un solo processo o thread sia consentito l'accesso a una risorsa comune in un dato momento.
- Controllo del flusso in presenza di dipendenze: assicurare che determinate operazioni vengano eseguite in una sequenza prestabilita.
- Comunicazione tra processi: consentire uno scambio controllato di dati tra processi o thread.

La sfida consiste nel risolvere questi problemi in modo efficiente, senza compromettere le prestazioni del sistema né causare effetti collaterali indesiderati come deadlock o livelock.

### Sezioni critiche

Una sezione critica (critical section) è un'area di codice in cui un processo o un thread accede a risorse condivise. Per preservare l'integrità dei dati ed evitare incoerenze, è necessario garantire che in ogni momento si trovi al massimo un processo in una sezione critica.

:::image{src="../media/kritischer-abschnitt.svg" alt="Tre processi accedono a una sezione critica attraverso un punto di sincronizzazione" caption="Sezione critica: la sincronizzazione assicura che solo un processo acceda contemporaneamente"}:::

:::quiz{src="03-01-grundlagen.quiz.json"}:::