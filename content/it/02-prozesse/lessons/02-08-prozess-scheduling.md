---
title: Pianificazione (scheduling) dei processi
chapter: 02-prozesse
lesson: 02-08-prozess-scheduling
order: 8
machine_translated: true
---
La pianificazione (scheduling) dei processi è un importante compito dei sistemi operativi, che ha l'obiettivo di suddividere in modo efficiente le risorse disponibili, in particolare del tempo di CPU, tra processi in concorrenza. Lo scheduler dei processi è la componente del sistema operativo che decide quale processo ottiene la CPU, quando e per quanto tempo. Queste decisioni hanno una grande influenza sulle prestazioni e sull'efficienza complessive del sistema.

Gli obiettivi della pianificazione (scheduling) dei processi variano a seconda del tipo di sistema:

- Per tutti i sistemi: equità (fairness), applicazione delle politiche (policy enforcement) e bilanciamento
- Per i sistemi a elaborazione batch: massimizzazione del throughput e minimizzazione del tempo di giro (turnaround)
- Per i sistemi interattivi: minimizzazione del tempo di risposta e garanzia della proporzionalità
- Per i sistemi in tempo reale: rispetto delle deadline e prevedibilità

È importante tenere presente che, secondo il «No Free Lunch Theorem» (Wolpert/Macready 1997), non esiste un algoritmo di scheduling universalmente ottimale, adatto allo stesso modo per tutti i casi d'uso. Pertanto le strategie di scheduling devono essere adattate alle richieste specifiche del rispettivo sistema.

### Algoritmi di scheduling

In questa sezione esamineremo alcuni algoritmi di scheduling semplici (o addirittura storici), per farsi un'idea di come funzionano gli algoritmi e quali problemi fondamentali devono risolvere.

#### First-Come First-Served (FCFS)

L'algoritmo FCFS è un algoritmo di scheduling semplice, non interrompibile. I processi vengono semplicemente elaborati nell'ordine del loro arrivo nella Ready-Queue (coda di attesa per i processi pronti all'esecuzione). Le persone conoscono questo algoritmo dalla vita quotidiana, ad esempio aspettando alla cassa del supermercato. Sebbene FCFS sia facile da implementare, ha lo svantaggio che anche processi di breve durata devono forse attendere a lungo la propria esecuzione, se si trovano dietro un processo lungo nella coda. Ciò può portare a un utilizzo inefficiente della CPU, in particolare se a processi intensivi di I/O seguono processi intensivi di CPU, poiché nel tempo in cui il processo intensivo di I/O attende l'hardware, un altro processo potrebbe eseguire calcoli. Quindi non solo il throughput complessivo del tempo di calcolo è subottimale, ma anche le altre risorse hardware non vengono sfruttate in modo ottimale.

#### Shortest Job First (SJF)

SJF è un algoritmo non interrompibile che seleziona come successivo il processo con il tempo di esecuzione previsto più breve. Questo approccio minimizza il tempo di attesa medio per un dato insieme di processi. Tuttavia SJF richiede che i tempi di esecuzione dei processi siano noti in anticipo, il che in pratica spesso non è il caso (tipicamente solo nei sistemi di elaborazione batch come i grandi calcolatori; nei sistemi in tempo reale viene invece utilizzata la variante interrompibile Shortest Remaining Time Next, vedere la lezione successiva). Inoltre esiste il rischio che i processi con tempo di esecuzione lungo vadano in inanizione (starvation), se arrivano continuamente job più brevi. SJF da solo è quindi quasi mai praticabile, a meno che non vengano poste regole, ad esempio che limitino il tempo di attesa massimo.

:::image{src="../media/scheduling-gantt.svg" alt="Diagramma di Gantt: FCFS con lunga attesa in convoglio rispetto a SJF con job brevi prima" caption="Perché SJF produce un tempo di attesa medio minore di FCFS (valori di esempio)"}:::

:::quiz{src="02-08-prozess-scheduling.quiz.json"}:::