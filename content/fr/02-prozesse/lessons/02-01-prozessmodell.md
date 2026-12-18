---
title: Modèle de processus
chapter: 02-prozesse
lesson: 02-01-prozessmodell
order: 1
machine_translated: true
---
## Aperçu

Les processus sont un concept fondamental des systèmes d'exploitation modernes et constituent la base de l'exécution des programmes, ce qui constitue en définitive la tâche principale des systèmes informatiques.

Nous commencerons par examiner le modèle de processus, qui représente l'abstraction d'un programme en cours d'exécution. Ensuite, nous étudierons les différents états qu'un processus peut traverser au cours de son cycle de vie, ainsi que les mécanismes de création de processus.

L'accent sera mis sur le concept de threads, qui, en tant que processus légers, permettent une parallélisation efficace à l'intérieur d'un processus.

L'implémentation des processus et des threads dans différents systèmes d'exploitation, en particulier dans Unix/Linux et Windows, sera également traitée. Cela nous donnera un aperçu des aspects pratiques de la gestion des processus dans des systèmes réels.

Enfin, nous nous consacrerons au thème de l'ordonnancement des processus. Nous présenterons différents algorithmes d'ordonnancement et évaluerons leur pertinence pour différents scénarios. Une attention particulière sera accordée au Completely Fair Scheduler (CFS), qui est utilisé dans les systèmes Linux modernes.

### Le processus comme abstraction

Un processus représente une abstraction dans les systèmes d'exploitation modernes. Il peut être défini comme un programme en exécution, c'est-à-dire une instance active d'un programme s'exécutant sur un ordinateur. Un programme peut donc être actif dans plusieurs processus. Plus généralement, un processus est une unité à laquelle du temps processeur peut être attribué et qui est exécutée par le processeur.

Cette unité d'activité se caractérise par plusieurs composants :

- un fil d'exécution, représenté par le compteur d'instructions (Program Counter), qui pointe sur l'instruction en cours (ou à exécuter ensuite),
- un état qui résulte du contenu des registres du processeur et de différentes tables système,
- ainsi que des ressources allouées telles que du temps CPU, de la mémoire vive et des fichiers ouverts (ressources).

L'abstraction du processus permet au système d'exploitation d'exécuter plusieurs programmes de façon quasi parallèle, en répartissant dynamiquement les ressources disponibles (en particulier le CPU) entre les processus actifs. C'est le fondement du concept de multiprogrammation.

:::quiz{src="02-01-prozessmodell.quiz.json"}:::
