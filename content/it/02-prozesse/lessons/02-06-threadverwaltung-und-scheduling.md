---
title: Gestione e pianificazione (scheduling) dei thread
chapter: 02-prozesse
lesson: 02-06-threadverwaltung-und-scheduling
order: 6
machine_translated: true
---
### Gestione e pianificazione (scheduling) dei thread

La gestione e lo scheduling dei thread possono avvenire su due livelli fondamentali: a livello di sistema operativo (Kernel-Level Threads) o a livello di applicazione (User-Level Threads). Nei Kernel-Level Threads è il sistema operativo a assumere la gestione completa. Questo è il caso normale per i sistemi operativi moderni. Ciò consente al sistema operativo di pianificare e gestire direttamente i thread, il che è utile quando un thread viene bloccato, poiché un altro thread dello stesso processo può immediatamente utilizzare la CPU.

I User-Level Threads, invece, vengono gestiti dal processo applicativo stesso, senza che il kernel ne sia a conoscenza. Ciò può essere utile in sistemi che non offrono supporto nativo per i thread, ma ha lo svantaggio che un thread bloccante può bloccare l'intero processo.

Lo scheduling dei thread segue principi simili a quelli della pianificazione (scheduling) dei processi, con algoritmi come Round-Robin o lo scheduling basato su priorità. Nei sistemi multiprocessore vengono impiegate tecniche speciali come lo scheduling *a gang* (Gang-Scheduling), in cui i thread appartenenti allo stesso insieme vengono eseguiti come gruppo su CPU diverse contemporaneamente. In questo modo si impedisce che i processi con molti thread ricevano più risorse dei processi con un solo thread.

### Problemi nel multi-threading

*[in lavorazione]*

### Thread in Java

Il linguaggio di programmazione Java offre un supporto integrato per i thread. I concetti principali della programmazione a thread in Java comprendono:

- La classe `Thread` e l'interfaccia `Runnable`
- Metodi per la creazione, il controllo e la sincronizzazione dei thread
- La parola chiave `synchronized` per la sicurezza dei thread

Esistono ulteriori concetti di multithreading (ad es. ThreadPool) e meccanismi di sincronizzazione in Java, che qui in questa sede omettiamo.

Un thread Java può essere creato estendendo la classe `Thread` o implementando l'interfaccia `Runnable`. Il metodo `run()` definisce il codice che viene eseguito nel thread. I thread vengono avviati con il metodo `start()`, che internamente chiama il metodo `run()`. Tipicamente i thread Java vengono mappati su thread del sistema operativo, ma non è obbligatorio. È pensabile (e le JVM per sistemi embedded lo fanno anche) implementare i thread Java come User-Level-Thread («Green»-Thread).

### POSIX-Threads

I POSIX-Threads, spesso denominati `pthreads`, sono un'interfaccia di programmazione C standardizzata per la creazione e la gestione dei thread in C/C++ e nei linguaggi di programmazione compatibili. Offrono un'API cross-platform per la programmazione a thread nei sistemi operativi simili a Unix. Le funzioni importanti dell'API pthreads comprendono:

- `pthread_create()` per creare nuovi thread
- `pthread_join()` per attendere la terminazione di un thread
- `pthread_mutex_lock()` e `pthread_mutex_unlock()` per la sincronizzazione dei thread