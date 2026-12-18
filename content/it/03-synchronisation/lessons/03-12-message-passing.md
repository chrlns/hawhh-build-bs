---
title: Message Passing
chapter: 03-synchronisation
lesson: 03-12-message-passing
order: 12
machine_translated: true
---
Il message passing è un paradigma di comunicazione in cui processi o thread condividono dati tra loro attraverso lo scambio di messaggi. A differenza degli approcci a memoria condivisa (shared memory) (che arrivano più avanti), il message passing consente una chiara separazione degli spazi di indirizzamento ed è particolarmente adatto ai sistemi distribuiti.

Le operazioni fondamentali del message passing sono:

- `send(destination, &message)`: invia un messaggio a un determinato destinatario
- `receive(source, &message)`: riceve un messaggio da un determinato mittente

Il message passing è vantaggioso perché la comunicazione è ridotta alla chiara spedizione e ricezione di messaggi e scala bene anche con molti partecipanti alla comunicazione.

### Comportamento di sincronizzazione

Il comportamento di sincronizzazione nel message passing può essere suddiviso in quattro categorie:

1. Invio bloccante: il mittente viene bloccato finché il messaggio non è stato confermato dal destinatario.
2. Invio non bloccante: il mittente continua la propria esecuzione appena il messaggio è stato inviato.
3. Ricezione bloccante: il destinatario viene bloccato finché non arriva un messaggio.
4. Ricezione non bloccante: il destinatario verifica la presenza di messaggi in arrivo e continua la propria esecuzione, indipendentemente dal fatto che un messaggio sia disponibile o meno.

La scelta del comportamento di sincronizzazione dipende dai requisiti specifici dell'applicazione e influenza le prestazioni e il comportamento del sistema.

### Indirizzamento

Nell'indirizzamento nel message passing si distingue tra indirizzamento diretto e indiretto:

- Indirizzamento diretto: il mittente specifica esplicitamente il destinatario del messaggio. Ciò richiede che il mittente conosca l'identità del destinatario.
- Indirizzamento indiretto: i messaggi vengono inviati a una stazione intermediaria (ad es. una mailbox o una porta), da cui possono essere ritirati dal destinatario. Ciò consente un disaccoppiamento tra mittente e destinatario.

L'indirizzamento indiretto può assumere diverse forme:

- Relazione n:m: mailbox generale con accesso arbitrario
- Relazione n:1: porta (solo un destinatario può accedere)
- Relazione 1:m: comunicazione broadcast
- Relazione 1:1: pipe (messaggio come flusso di byte)

Il message passing può essere implementato in modi diversi; in Java, ad esempio, ciò potrebbe essere realizzato tramite le pipe, che esamineremo più in dettaglio nella sezione seguente.

:::quiz{src="03-12-message-passing.quiz.json"}:::