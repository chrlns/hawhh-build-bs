---
title: Pianificazione (scheduling) dell'I/O e ottimizzazione
chapter: 06-eingabeausgabe
lesson: 06-07-io-scheduling
order: 7
machine_translated: true
---
La gestione efficiente delle operazioni di input e output è un ulteriore aspetto dei sistemi operativi. La pianificazione (scheduling) dell'I/O e l'ottimizzazione mirano a migliorare le prestazioni del sistema nel suo complesso, minimizzando la latenza, massimizzando il throughput e ottimizzando l'utilizzo delle risorse.

### Fondamenti della pianificazione dell'I/O

Lo I/O scheduling si riferisce all'ordine in cui le richieste di input e di output vengono elaborate. Un I/O scheduler efficiente deve tenere conto di obiettivi diversi, spesso in concorrenza tra loro:

- minimizzazione del tempo di ricerca (nei dischi rigidi meccanici)
- priorità alle richieste time-critical
- equità (fairness) tra i diversi processi
- massimizzazione del throughput complessivo
- rispetto delle condizioni di timing

### Algoritmi di I/O scheduling

Esistono diversi algoritmi per lo I/O scheduling, che vengono impiegati a seconda del caso d'uso e delle caratteristiche hardware. Gli approcci classici sono:

#### First-Come, First-Served (FCFS)

L'approccio più semplice tratta le richieste nell'ordine del loro arrivo. Sebbene equo, FCFS può portare a prestazioni subottimali, in particolare nei dischi rigidi meccanici, poiché non tiene conto della località spaziale.

#### Shortest Seek Time First (SSTF)

Questo algoritmo sceglie la richiesta che richiede il minor tempo di ricerca dalla posizione corrente della testa di lettura. SSTF può aumentare il throughput, ma comporta il rischio di inanizione (starvation) delle richieste relative a settori lontani.

#### SCAN (elevator algorithm)

L'algoritmo SCAN muove la testa di lettura in una direzione lungo il disco e serve tutte le richieste prima di invertire la direzione. Ciò riduce il tempo di attesa medio e previene l'inanizione.

#### C-SCAN (circular SCAN)

Una variante di SCAN, in cui la testa di lettura, una volta raggiunto il track più esterno, ritorna direttamente all'inizio, senza servire richieste durante il ritorno. Ciò determina un tempo di attesa più uniforme per tutti i track.

### Tecniche di ottimizzazione

Oltre alla pianificazione esistono ulteriori tecniche per ottimizzare le prestazioni di I/O:

#### Caching e buffering

Memorizzando temporaneamente nella memoria principale i dati consultati più frequentemente, si possono evitare accessi ripetuti a supporti di memorizzazione più lenti. Il kernel Linux, ad esempio, utilizza una cache per mantenere in RAM il contenuto dei file e i metadati.

#### Read-ahead e write-back

Le tecniche di read-ahead anticipano gli accessi in lettura futuri e caricano proattivamente i dati nella cache. Il write-back ritarda la scrittura sul disco rigido, per raggruppare più operazioni di scrittura e ridurre il numero di operazioni fisiche di I/O.

#### I/O merging e sorting

Le richieste di I/O adiacenti o sovrapposte possono essere aggregate per ridurre il numero di accessi fisici. Il sorting ordina le richieste in base alla loro posizione fisica sul supporto di memorizzazione, per minimizzare il tempo di ricerca.

### Scheduler di I/O di Linux

Il kernel Linux offre diversi scheduler di I/O, selezionabili in base al workload e alle caratteristiche hardware:

- CFQ (Completely Fair Queuing): ripartisce equamente la banda di I/O disponibile tra tutti i processi.
- Deadline: garantisce una latenza massima per le richieste di lettura e di scrittura.
- NOOP: un semplice scheduler FIFO, utilizzato principalmente per le unità a stato solido (SSD).

La scelta dello scheduler ottimale dipende da fattori come il tipo di supporto di memorizzazione, le caratteristiche del workload e i requisiti delle applicazioni.

:::quiz{src="06-07-io-scheduling.quiz.json"}:::