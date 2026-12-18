---
title: Shortest Remaining Time Next
chapter: 02-prozesse
lesson: 02-09-shortest-remaining-time-next
order: 9
machine_translated: true
---
#### Shortest Remaining Time Next

Questa è una variante interrompibile dell'algoritmo SJF. Qui viene selezionato il processo con il tempo di esecuzione rimanente più breve. Quando arriva un nuovo processo, il suo tempo di esecuzione viene confrontato con il tempo rimanente del processo attualmente in esecuzione. Se il tempo del nuovo processo è più breve, il processo in esecuzione viene interrotto. Questo algoritmo ottimizza il tempo di risposta per i processi brevi, ma può anch'esso portare all'inanizione (starvation) di processi più lunghi.

#### Round-Robin

Round-Robin è un algoritmo diffuso per i sistemi interattivi. A ogni processo viene assegnata una porzione di tempo fissa (quantum). Quando questa scade, il processo viene interrotto e spostato in fondo alla Ready-Queue. Questo approccio garantisce l'equità (fairness) e impedisce la monopolizzazione della CPU da parte di singoli processi. La scelta ottimale della dimensione del quantum è importante: porzioni di tempo troppo brevi portano a un overhead eccessivo dovuto a frequenti cambi di contesto, mentre porzioni di tempo troppo lunghe peggiorano il tempo di risposta (interattività) per i processi brevi.

Round-Robin viene spesso utilizzato in una variante o nell'altra, spesso in combinazione con classi di priorità.

:::info{title="Interruzione dei processi in esecuzione"}
Come interrompe il sistema operativo un processo in esecuzione?
Questo è possibile con un'interruzione di timer: il kernel programma il timer sulla lunghezza del quantum e l'handler delle interruzioni del timer si assicura che lo scheduler venga chiamato. Lo scheduler può quindi selezionare il processo successivo.

Deve naturalmente essere garantito che il processo in esecuzione non possa disattivare o modificare le interruzioni. In User Mode ciò non gli è possibile.
:::

#### Scheduling basato su priorità

Con questo approccio a ogni processo viene assegnata una priorità. Lo scheduler seleziona sempre il processo con la priorità più alta. Le priorità possono essere statiche (assegnate in modo fisso) o dinamiche (adattate durante il tempo di esecuzione) oppure una combinazione di entrambe (priorità base fissa con componente dinamica). Spesso all'interno di una classe di priorità viene applicato il metodo Round-Robin. Un'estensione di questo concetto è il Multilevel Feedback Queueing, in cui i processi possono cambiare tra diverse classi di priorità in base al loro comportamento.

### Scheduling UNIX tradizionale

Lo scheduling UNIX tradizionale si basa su un algoritmo multilivello con feedback, con Round-Robin all'interno delle singole classi di priorità. Le priorità vengono ricalcolate regolarmente (tipicamente una volta al secondo), tenendo conto del consumo di CPU, di un valore «nice» e di una priorità base. Questo sistema privilegia i processi interattivi e consente agli utenti di influenzare la priorità dei loro processi regolando il valore nice.

### Scheduling in Windows

Anche Windows NT utilizza un sistema multilivello con feedback con 32 classi di priorità, suddivise in due categorie: «tempo reale» (16-31) e «variabile» (0-15). Il sistema esegue lo scheduling dei thread anziché dei processi. Nella categoria variabile le priorità vengono adattate dinamicamente, e la priorità di un thread aumenta quando attende un evento, e diminuisce quando consuma una porzione di tempo intera. Windows offre inoltre API che consentono agli sviluppatori di controllare le priorità dei processi e dei thread.

:::quiz{src="02-09-shortest-remaining-time-next.quiz.json"}:::