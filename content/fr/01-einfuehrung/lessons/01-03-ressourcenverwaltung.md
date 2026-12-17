---
title: Gestion des ressources
chapter: 01-einfuehrung
lesson: 01-03-ressourcenverwaltung
order: 3
machine_translated: true
---
### Gestion des ressources

Un autre aspect central d'un système d'exploitation est la gestion efficace des ressources matérielles disponibles (Betriebsmittel) (Tanenbaum 1995, p. 7). Cela comprend :

- Ordonnancement du temps CPU (Scheduling)
- Gestion de la mémoire (mémoire vive et stockage fixe)
- Gestion des périphériques d'entrée et de sortie (de manière générale : matériel)
- Coordination de processus et de threads concurrents

Le système d'exploitation doit garantir que les ressources limitées du système informatique sont utilisées de manière efficace. Il décide quel programme peut accéder à quelles ressources et quand, et veille à une répartition équitable des ressources entre les programmes en cours d'exécution.

Un exemple parlant de la gestion des ressources est l'exécution de plusieurs programmes simultanément. Le système d'exploitation doit décider comment le temps CPU est réparti entre les programmes, comment la mémoire vive disponible est attribuée et comment les conflits lors d'accès simultanés aux composantes matérielles sont résolus.

Grâce à cette gestion complète des ressources, le système d'exploitation permet l'exploitation efficace et parallèle de plusieurs programmes sur un seul système informatique, ce qui constitue la base des systèmes multitâches modernes (Silberschatz et al. 2018). Le perfectionnement des systèmes d'exploitation est donc né d'un simple besoin, car autrement le matériel de plus en plus complexe ne pouvait pas être utilisé de manière sensée. Voilà une bonne raison de jeter un bref regard sur l'histoire des systèmes d'exploitation.

:::quiz{src="01-03-ressourcenverwaltung.quiz.json"}:::
