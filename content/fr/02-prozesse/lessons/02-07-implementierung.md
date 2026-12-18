---
title: Implémentation des processus et des threads
chapter: 02-prozesse
lesson: 02-07-implementierung
order: 7
machine_translated: true
---
### Implémentation dans Unix/Linux

Dans les systèmes Unix/Linux, l'implémentation des processus et des threads repose sur un concept unifié, désigné sous le nom de «Task». Chaque task, qu'il s'agisse d'un processus ou d'un thread, est identifié par une ID de task unique. Cette architecture permet au noyau de traiter les processus et les threads de manière largement identique, ce qui est assurément efficace.

La création de processus dans Unix/Linux se fait traditionnellement par l'appel système `fork()`. Cet appel crée une copie exacte du processus appelant, le nouveau processus étant désigné comme processus fils. L'appel `fork()` revient deux fois : une fois dans le processus parent et une fois dans le processus enfant nouvellement créé. Pour exécuter un code différent dans le processus parent et dans le processus enfant, on vérifie la valeur de retour de `fork()` : s'elle est de 0, nous nous trouvons dans le processus enfant.

Pour l'implémentation des threads, Linux offre une variante spéciale de la commande `fork()` : `clone()`[^fn1]. L'appel système `clone()` offre la possibilité de définir précisément, via des paramètres, la part du contexte de processus et de l'espace d'adressage communs. Cela permet un contrôle granulaire de la manière dont les ressources doivent être partagées entre le processus parent et la task nouvellement créée.

Les premières implémentations de fork étaient inefficaces, car la mémoire du processus parent était effectivement copiée. Ceci n'est plus le cas aujourd'hui, car, grâce à la mémoire virtuelle, il est possible de partager la mémoire avec le processus parent aussi longtemps qu'aucun accès en écriture n'a lieu (copy on write). Si un appel système exec suit fork, cette copie inutile disparaît. Il existe aujourd'hui dans l'API POSIX également un appel système posix_spawn, qui simplifie la création d'un processus entièrement nouveau.

### Implémentation dans Windows

Contrairement à Unix/Linux, Windows poursuit une autre approche dans l'implémentation des processus et des threads. Windows offre un support complet et natif des threads, qui sont considérés comme les unités d'exécution de base. Les processus dans Windows servent principalement de conteneurs de ressources, tandis que les threads représentent les véritables unités exécutables.

La création de processus dans Windows se fait par l'appel système `CreateProcess()`. Cet appel est plus vaste que le `fork()` Unix et combine les fonctionnalités de `fork()` et de `exec()` en un seul appel. `CreateProcess()` crée un nouveau processus et charge simultanément le code programme dans l'espace d'adressage du nouveau processus. L'appel retourne un «handle» vers le nouveau processus, qui sert de référence d'objet pour les opérations ultérieures.

Les threads sont créés dans Windows par l'appel d'API `CreateThread()`. Chaque thread dans Windows est un thread de niveau noyau (Kernel-Level-Thread), ce qui signifie que l'ordonnancement est effectué directement par le noyau du système d'exploitation. Windows offre une série de fonctions d'API pour la gestion des threads, notamment `GetCurrentThread()`, `SuspendThread()`, `ResumeThread()`, `Sleep()` et `CloseHandle()`.

Une différence importante avec Unix/Linux est que Windows ne maintient pas de relation parent-enfant automatique entre les processus après la création. Au lieu de cela, Windows offre la possibilité de regrouper des processus au moyen de ce qu'on appelle des objets Job (appel système `CreateJobObject()`), ce qui permet une gestion commune de processus.

[^fn1]: https://man7.org/linux/man-pages/man2/clone.2.html

:::quiz{src="02-07-implementierung.quiz.json"}:::
