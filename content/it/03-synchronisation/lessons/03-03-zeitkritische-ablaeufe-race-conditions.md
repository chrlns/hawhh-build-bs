---
title: Decorrenze critiche (Race Conditions)
chapter: 03-synchronisation
lesson: 03-03-zeitkritische-ablaeufe-race-conditions
order: 3
machine_translated: true
---
### Decorrenze critiche (Race Conditions)

Una *race condition* si verifica quando il risultato di un'operazione dipende dall'ordine temporale o dal tempismo di altri eventi non controllabili. In ambienti multiprocessore o multithreading le race conditions possono portare a un comportamento imprevedibile e a incoerenze dei dati.

Un esempio tipico di race condition è l'incremento simultaneo di una variabile condivisa da parte di più thread. Se l'operazione non è atomica, possono verificarsi risultati errati.

Un esempio:
Supponiamo di avere un conto bancario con un saldo di 100 euro. Due persone (processi), Alice e Bob, entrambi con accesso al conto, cercano contemporaneamente di prelevare 50 euro.

Il prelievo avviene in due passaggi:

1. Verifica del saldo: se il saldo è sufficiente, il prelievo viene approvato.
2. Aggiornamento del saldo: il saldo viene ridotto dell'importo prelevato.

Ora accade quanto segue:

- Alice verifica il saldo e vede che sono presenti 100 euro. Approva il prelievo di 50 euro.
- Prima che Alice possa aggiornare il saldo, Bob verifica il saldo e vede anch'egli 100 euro. Egli approva anch'esso il prelievo di 50 euro.
- Alice aggiorna il saldo a 50 euro ($100 - 50 = 50$).
- Bob aggiorna il saldo a 50 euro ($100 - 50 = 50$), senza sapere che Alice ha già prelevato 50 euro.

Il risultato è che il saldo ora ammonta a 50 euro, sebbene siano stati prelevati in totale 100 euro. Questo è un esempio classico di race condition, in cui due processi (Alice e Bob) accedono contemporaneamente a una risorsa comune (il conto bancario) e i risultati sono incoerenti.

Per evitare le race conditions, è necessario impiegare meccanismi di sincronizzazione come mutex-lock, semafori o operazioni atomiche, che esamineremo più in dettaglio più avanti. Questi garantiscono che le sezioni critiche del codice vengano eseguite in una sequenza controllata e prevedibile.

L'individuazione e la rimozione delle race conditions sono una delle maggiori sfide nello sviluppo di sistemi concorrenti. Moderni strumenti di sviluppo e analisi statica del codice possono aiutare a identificare tempestivamente eventuali race conditions.

:::quiz{src="03-03-zeitkritische-ablaeufe-race-conditions.quiz.json"}:::