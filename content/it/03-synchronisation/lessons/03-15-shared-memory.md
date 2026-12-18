---
title: Memoria condivisa
chapter: 03-synchronisation
lesson: 03-15-shared-memory
order: 15
machine_translated: true
---
### Memoria condivisa

La memoria condivisa (shared memory) è un meccanismo efficiente per la comunicazione tra processi nei sistemi UNIX, che consente a più processi di accedere a un'area di memoria comune. Ciò permette una veloce trasmissione dei dati tra processi, poiché non sono necessarie operazioni di copia.

L'uso della memoria condivisa in UNIX avviene tipicamente in tre passaggi:

1. Creazione o ricerca di una regione di memoria condivisa:

    ```
    shmid = shmget(key, size, flag)
    ```

2. Collegamento allo spazio di indirizzamento di un processo («shared memory attach»):

    ```
    virt_addr = shmat(shmid, &addr, flag)
    ```

3. Accesso all'area di memoria condivisa tramite normali operazioni di memoria

Nell'uso della memoria condivisa è importante tenere presente che la sincronizzazione dell'accesso all'area di memoria comune è responsabilità del programmatore. A tal fine è necessario utilizzare meccanismi di sincronizzazione aggiuntivi come semafori o mutex, per evitare race conditions o corruzione dei dati.

### Code di messaggi

Le code di messaggi (message queues) offrono nei sistemi UNIX un approccio strutturato per la comunicazione asincrona tra processi. Esse consentono ai processi di depositare messaggi in una coda e di riceverli da essa.

L'uso delle code di messaggi in UNIX avviene tipicamente nei seguenti passaggi:

1. Creazione o accesso a una coda di messaggi:

    ```
    msgqid = msgget(key, flag)
    ```

2. Invio di un messaggio:

    ```
    msgsnd(msgqid, &msg, length, flag)
    ```

3. Ricezione di un messaggio:

    ```
    msgrcv(msgqid, &msg, maxlength, type, flag)
    ```

Nell'operazione `msgrcv` il destinatario può cercare messaggi di un tipo specifico. Se non viene trovato un messaggio adatto, il destinatario può, a seconda del flag impostato, bloccarsi o ricevere un messaggio di errore.

Le code di messaggi offrono un modo flessibile per la comunicazione tra processi, in particolare quando è richiesta una comunicazione asincrona e tipizzata. Esistono anche altri sistemi di bus, che si trovano piuttosto a un livello applicativo superiore, ad es. *dbus*.

### Socket

I socket rappresentano nei sistemi UNIX un'interfaccia versatile per la comunicazione di rete. Essi consentono sia la comunicazione locale sia quella su rete tra processi.

L'uso dei socket segue tipicamente il modello client-server:

- Il server crea un socket, lo associa a un indirizzo e a un numero di porta specifico e attende connessioni in entrata.
- I client creano un socket e si collegano all'indirizzo (più la porta) del server.
- Dopo una connessione riuscita, entrambe le parti possono inviare e ricevere dati.

In Java, la programmazione dei socket è supportata dalle classi del pacchetto `java.net`.

I socket offrono un modo flessibile ed efficiente per la comunicazione tra processi, in particolare per sistemi distribuiti e applicazioni di rete. Sono un componente fondamentale dei moderni sistemi operativi e costituiscono la base per molti protocolli e servizi di rete di livello superiore.

:::quiz{src="03-15-shared-memory.quiz.json"}:::