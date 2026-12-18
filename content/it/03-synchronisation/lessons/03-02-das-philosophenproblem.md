---
title: Il problema dei filosofi
chapter: 03-synchronisation
lesson: 03-02-das-philosophenproblem
order: 2
machine_translated: true
---
### Il problema dei filosofi

Il problema dei filosofi, formulato per la prima volta da Edsger Dijkstra, è un esempio classico di problemi di sincronizzazione nell'informatica. Esso illustra le sfide nell'assegnazione delle risorse e nell'evitamento dei deadlock.

Il problema descrive una situazione in cui $n$ filosofi sono seduti attorno a un tavolo rotondo. Ogni filosofo ha davanti a sé un piatto di spaghetti e una forchetta tra sé e il proprio vicino. Per poter mangiare, un filosofo ha bisogno di due forchette. I filosofi alternano le attività di pensare e mangiare, dovendo per mangiare prendere entrambe le forchette adiacenti.

La sfida consiste nello sviluppare un algoritmo che consenta a tutti i filosofi di mangiare a turno, senza che sorgano problemi (ad es. se tutti contemporaneamente prendono la forchetta destra e attendono quella sinistra) o che singoli filosofi muoiano di fame (cioè non ottengano mai la possibilità di mangiare).

*[in lavorazione]*

### Requisiti delle soluzioni per la mutua esclusione

Soluzioni efficaci per la mutua esclusione devono soddisfare i seguenti criteri:

1. *Mutua esclusione*: a nessun momento deve trovarsi più di un processo nella sezione critica.
2. *Progresso*: i processi all'esterno della sezione critica non devono ostacolare altri processi nell'ingresso nella sezione critica.
3. *Attesa limitata*: nessun processo deve dover attendere all'infinito l'ingresso nella sezione critica.
4. *Prestazioni*: la soluzione non dovrebbe compromettere eccessivamente le prestazioni del sistema.
5. *Equità*: tutti i processi dovrebbero avere le stesse possibilità di entrare nella sezione critica.
6. *Scalabilità*: la soluzione dovrebbe funzionare in modo efficiente anche con un numero elevato di processi.