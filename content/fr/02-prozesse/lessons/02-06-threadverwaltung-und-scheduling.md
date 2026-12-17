---
title: Gestion et ordonnancement des threads
chapter: 02-prozesse
lesson: 02-06-threadverwaltung-und-scheduling
order: 6
machine_translated: true
---
### Gestion et ordonnancement des threads

La gestion et l'ordonnancement des threads peuvent se faire à deux niveaux fondamentaux : au niveau du système d'exploitation (Kernel-Level-Threads) ou au niveau applicatif (User-Level-Threads). Avec les Kernel-Level-Threads, c'est le système d'exploitation qui prend en charge la gestion complète. C'est le cas normal pour les systèmes d'exploitation modernes. Cela permet au système d'exploitation de planifier et de gérer directement les threads, ce qui est utile lorsqu'un thread est bloqué, car un autre thread du même processus peut alors immédiatement utiliser le CPU.

Les User-Level-Threads, en revanche, sont gérés par le processus applicatif lui-même, sans que le noyau en ait connaissance. Cela peut être utile dans les systèmes qui n'offrent pas de support natif des threads, mais présente l'inconvénient qu'un thread bloquant peut bloquer l'ensemble du processus.

L'ordonnancement des threads suit des principes similaires à ceux de l'ordonnancement des processus, avec des algorithmes tels que Round-Robin ou l'ordonnancement basé sur les priorités. Dans les systèmes multiprocesseurs, des techniques spéciales comme l'*ordonnancement de gang* (Gang-Scheduling) sont utilisées, où des threads liés sont exécutés en groupe, simultanément, sur différents CPU. Cela empêche que les processus avec beaucoup de threads reçoivent plus de ressources que les processus avec un seul thread.

### Problèmes du multi-threading

*[en cours]*

### Threads en Java

Le langage de programmation Java offre une intégration du support des threads. Les concepts principaux de la programmation par threads en Java comprennent :

- La classe `Thread` et l'interface `Runnable`
- Des méthodes pour la création, le contrôle et la synchronisation de threads
- Le mot-clé `synchronized` pour la sécurité des threads

Il existe d'autres concepts de multithreading (par exemple les pools de threads, ThreadPools) et des mécanismes de synchronisation dans Java, que nous laissons de côté à cet endroit.

Un thread Java peut être créé en étendant la classe `Thread` ou en implémentant l'interface `Runnable`. La méthode `run()` définit le code qui est exécuté dans le thread. Les threads sont démarrés avec la méthode `start()`, qui appelle en interne la méthode `run()`. Typiquement, les threads Java sont mappés sur des threads de système d'exploitation, mais ce n'est pas obligatoire. Il est envisageable (et les JVM pour systèmes embarqués le font aussi) d'implémenter les threads Java comme des User-Level-Threads («threads verts», Green-Threads).

### Threads POSIX

Les threads POSIX, souvent désignés par `pthreads`, sont une interface de programmation C standardisée pour la création et la gestion de threads en C/C++ et dans les langages de programmation donc compatibles. Ils offrent une API multiplateforme pour la programmation par threads dans les systèmes d'exploitation de type Unix. Les fonctions importantes de l'API pthreads comprennent :

- `pthread_create()` pour créer de nouveaux threads
- `pthread_join()` pour attendre la terminaison d'un thread
- `pthread_mutex_lock()` et `pthread_mutex_unlock()` pour la synchronisation des threads
