---
title: Stati e gestione dei processi
chapter: 02-prozesse
lesson: 02-03-prozessverwaltung
order: 3
machine_translated: true
---
### Pseudo-parallellismo

Nei sistemi operativi moderni l'illusione del parallelismo viene creata mediante un concetto denominato pseudo-parallellismo o multiprogrammazione. Questo concetto consente di eseguire più processi apparentemente contemporaneamente, anche se è disponibile un solo processore. Anche se oggi sono di solito sempre disponibili più core CPU, tipicamente il numero di processi è comunque molto maggiore del numero di core CPU. Quindi più processi si trovano contemporaneamente nella memoria principale e competono per le risorse disponibili, in particolare il tempo di CPU. Il sistema operativo esegue un cambio regolare del processo attivo, e a ogni cambio i contenuti dei registri, ovvero il contesto del processo, vengono salvati. Questa operazione è denominata cambio di contesto. L'assegnazione della CPU a un processo avviene tramite una componente specifica del sistema operativo, il cosiddetto scheduler. Il pseudo-parallellismo è ottenuto tramite il rapido passaggio tra i processi, che di solito non è percepibile dall'utente ($< 50$ ms). Ciò migliora le prestazioni percepite del sistema a scapito dell'efficienza complessiva, poiché dello tempo di CPU viene richiesto allo scheduler.

### Stati dei processi

Durante la sua durata, un processo attraversa vari stati.

Gli stati fondamentali che un processo può assumere sono:

- Pronto (Ready): il processo è pronto all'esecuzione e attende di essere assegnato alla CPU dallo scheduler.
- In esecuzione (Running): il processo viene attualmente eseguito dalla CPU.
- Bloccato (Waiting): il processo attende un evento, ad esempio il completamento di un'operazione di I/O.

Inoltre, oltre a questi stati principali, esistono gli stati «Creato» (durante la creazione del processo) e «Terminato» (alla fine del processo). Il passaggio tra questi stati è controllato dal sistema operativo e si basa su decisioni di pianificazione (scheduling) ed eventi di sistema. Un processo nello stato «Pronto» può essere selezionato dallo scheduler e portato nello stato «In esecuzione». Un processo in esecuzione può essere riportato nello stato «Pronto» mediante lo scadere di una porzione di tempo (preemption) oppure passare allo stato «Bloccato» tramite un'operazione bloccante. Quando si verifica l'evento atteso, un processo bloccato passa di nuovo nello stato «Pronto».

:::image{src="../media/prozess-zustandsdiagramm.svg" alt="Diagramma degli stati: Nuovo, Pronto, In esecuzione, Bloccato, Terminato, con transizioni" caption="Il modello degli stati di un processo in sintesi"}:::

### Creazione dei processi

La creazione di nuovi processi avviene nei sistemi operativi costantemente e per vari motivi. Tra i motivi principali vi è l'inizializzazione del sistema durante l'avvio (boot), in cui vengono avviati processi iniziali come processi in primo piano per le interazioni con gli utenti e processi in background (daemon o servizi). Altri motivi sono le chiamate di sistema da parte di processi in esecuzione, le richieste degli utenti tramite l'avvio di programmi e l'inizializzazione di job batch nei sistemi a elaborazione batch. L'implementazione della creazione dei processi avviene di regola tramite una chiamata di sistema.

:::quiz{src="02-03-prozessverwaltung.quiz.json"}:::