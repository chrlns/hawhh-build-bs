---
title: Hiérarchies de processus
chapter: 02-prozesse
lesson: 02-04-prozesshierarchien
order: 4
machine_translated: true
---
### Hiérarchies de processus

Dans les systèmes Unix, les processus forment une structure hiérarchique. Chaque processus possède une ID de processus unique (PID) et, à l'exception du processus init (PID 1 ou 0), est le fils d'un autre processus. Cette relation parent-enfant persiste pendant toute la durée de vie des processus. La hiérarchie des processus dans Unix commence avec le processus init, qui est lancé comme premier processus pendant l'initialisation du système. Tous les autres processus sont des descendants directs ou indirects de ce processus init. Cette hiérarchie permet une gestion structurée des processus et prend en charge des concepts tels que les groupes de processus.

Mais que devient le processus enfant lorsqu'un processus parent est terminé ? Ceci n'est pas un problème : lorsque un processus parent est terminé, ses processus enfants sont généralement réattribués au processus init.

### Terminaison de processus

La cessation d'un processus, également appelée terminaison de processus, peut se produire pour diverses raisons. Principalement, on distingue entre terminaison volontaire et involontaire. Une terminaison volontaire se produit lorsqu'un processus a terminé sa tâche avec succès ou lorsqu'il a lui-même détecté une erreur et se termine par la suite. La terminaison involontaire peut être déclenchée par le système d'exploitation en raison d'erreurs graves (par exemple des violations d'accès mémoire) ou par d'autres processus au moyen d'appels système spéciaux (comme `kill`[^fn1] dans UNIX ou `TerminateProcess`[^fn2] dans Windows). Lors de la terminaison d'un processus, toutes les ressources occupées par le processus sont libérées, y compris la mémoire vive, les fichiers ouverts et les tampons E/S. Le système d'exploitation veille à ce que tous les processus enfants du processus terminé soient soit terminés, soit réattribués à un autre processus (typiquement le processus init), afin d'éviter les processus orphelins.


[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess

:::quiz{src="02-04-prozesshierarchien.quiz.json"}:::
