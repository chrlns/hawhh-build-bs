---
title: Implementazione di processi e thread
chapter: 02-prozesse
lesson: 02-07-implementierung
order: 7
machine_translated: true
---
### Implementazione in Unix/Linux

Nei sistemi Unix/Linux l'implementazione di processi e thread si basa su un concetto unificato, denominato «Task». Ogni task, sia che si tratti di un processo o di un thread, viene identificato tramite un ID del task univoco. Questa architettura consente al kernel di trattare processi e thread in larga misura allo stesso modo, il che è certamente efficiente.

La creazione dei processi in Unix/Linux avviene tradizionalmente tramite la chiamata di sistema `fork()`. Questa chiamata crea una copia esatta del processo che la effettua, e il nuovo processo viene denominato processo figlio. La chiamata `fork()` ritorna due volte: una volta nel processo genitore e una volta nel nuovo processo figlio generato. Per eseguire codice diverso nel genitore e nel figlio, viene controllato il valore di ritorno di `fork()`: se è 0 ci si trova nel processo figlio.

Per l'implementazione dei thread Linux offre una variante specifica della chiamata `fork()`: `clone()`[^fn1]. La chiamata di sistema `clone()` offre la possibilità di definire con precisione, tramite parametri, la porzione del contesto di processo e dello spazio di indirizzi comuni. Ciò consente un controllo granulare su quali risorse debbano essere condivise tra il processo genitore e il nuovo task creato.

Le prime implementazioni del fork erano inefficienti, perché effettivamente la memoria del processo genitore veniva copiata. Oggi questo non avviene più, poiché grazie alla memoria virtuale è possibile condividere la memoria con il processo genitore finché non avviene un accesso in scrittura (copy on write). Se al fork segue una chiamata di sistema exec, questa copia inutile viene eliminata. Nel frattempo esiste anche nella API POSIX una chiamata di sistema posix_spawn, che semplifica la creazione di un processo completamente nuovo.

### Implementazione in Windows

A differenza di Unix/Linux, Windows persegue un approccio diverso nell'implementazione di processi e thread. Windows offre un supporto completo e nativo per i thread, che vengono considerati le unità di esecuzione fondamentali. I processi in Windows servono principalmente come contenitori di risorse, mentre i thread rappresentano le unità effettivamente eseguibili.

La creazione dei processi in Windows avviene tramite la chiamata di sistema `CreateProcess()`. Questa chiamata è più articolata del `fork()` di Unix e combina le funzionalità di `fork()` ed `exec()` in un'unica chiamata. `CreateProcess()` crea un nuovo processo e carica contemporaneamente il codice programma nello spazio di indirizzi del nuovo processo. La chiamata restituisce un «handle» sul nuovo processo, che serve come riferimento a oggetto per ulteriori operazioni.

I thread in Windows vengono creati tramite la chiamata API `CreateThread()`. Ogni thread in Windows è un Kernel-Level-Thread, il che significa che lo scheduling viene eseguito direttamente dal kernel del sistema operativo. Windows offre una serie di funzioni API per la gestione dei thread, tra cui `GetCurrentThread()`, `SuspendThread()`, `ResumeThread()`, `Sleep()` e `CloseHandle()`.

Una differenza importante rispetto a Unix/Linux è che Windows non mantiene una relazione automatica genitore-figlio tra i processi dopo la creazione. Windows offre però la possibilità di raggruppare i processi tramite i cosiddetti oggetti job (chiamata di sistema `CreateJobObject()`), il che consente una gestione comune dei processi.

[^fn1]: https://man7.org/linux/man-pages/man2/clone.2.html

:::quiz{src="02-07-implementierung.quiz.json"}:::