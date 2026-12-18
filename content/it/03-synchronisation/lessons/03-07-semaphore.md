---
title: Semafori
chapter: 03-synchronisation
lesson: 03-07-semaphore
order: 7
machine_translated: true
---
I semafori sono un concetto per la sincronizzazione dei processi, introdotto nel 1965 da Edsger W. Dijkstra. Un semaforo è un meccanismo di blocco che blocca o sblocca i processi in determinate condizioni. La struttura di base di un semaforo è costituita da una variabile contatore intera $S \geq 0$, da una coda di attesa per i processi e da due funzioni di accesso atomiche:

- P(S) («passare»): cerca di ottenere l'autorizzazione a passare. Se S == 0, il processo viene inserito nella coda di attesa; altrimenti S viene decrementato e il processo può entrare.
- V(S) («lasciare»): segnala l'uscita dalla sezione critica, incrementa S e, se necessario, sveglia un processo in attesa.

L'implementazione dei semafori avviene tipicamente tramite il sistema operativo, mentre la non interrompibilità delle operazioni è garantita dal supporto hardware (ad esempio tramite il comando «TestAndSet»).

### Semafori generici

I semafori generici vengono inizializzati con un valore n > 0 e possono essere utilizzati per la gestione di più risorse. Le operazioni P(S) e V(S) sono definite come segue:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S--;

V(S): S++;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

I semafori generici sono particolarmente adatti alla gestione dei buffer e al rispetto delle condizioni di sequenza, come nel problema «produttore-consumatore».

### Semafori binari (Mutex)

Un semaforo binario, talvolta chiamato anche mutex (mutua esclusione), è un caso speciale del semaforo generico in cui S può assumere solo i valori 0 e 1. Viene tipicamente utilizzato per la mutua esclusione nell'accesso a risorse condivise. Le operazioni sono simili a quelle dei semafori generici, ma nella operazione V, S viene impostata direttamente a 1:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S = 0;

V(S): S = 1;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

I mutex sono spesso implementati nei linguaggi di programmazione o nelle librerie di threading come pthreads.

Sebbene un mutex venga considerato un caso speciale di semaforo, in librerie come pthreads esiste però una differenza decisiva in pratica: i semafori possono di norma essere utilizzati da qualsiasi processo senza restrizioni. Ogni processo può chiamare P o V. Un mutex può di norma essere sbloccato solo dal processo che lo ha anche bloccato.

:::quiz{src="03-07-semaphore.quiz.json"}:::