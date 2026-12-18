---
title: États et gestion des processus
chapter: 02-prozesse
lesson: 02-03-prozessverwaltung
order: 3
machine_translated: true
---
### Pseudo-parallélisme

Dans les systèmes d'exploitation modernes, l'illusion du parallélisme est produite par un concept appelé pseudo-parallélisme ou multiprogrammation. Ce concept permet d'exécuter plusieurs processus de manière apparemment simultanée, même si un seul processeur est disponible. Certes, aujourd'hui, plusieurs cœurs CPU sont généralement disponibles, mais le nombre de processus est typiquement nettement supérieur au nombre de cœurs CPU. Il se trouve donc plusieurs processus simultanément dans la mémoire vive et ils rivalisent pour les ressources disponibles, en particulier le temps CPU. Le système d'exploitation effectue un changement régulier du processus actif, où à chaque changement le contenu des registres, c'est-à-dire le contexte du processus, est sauvegardé. Ce processus est appelé changement de contexte. L'attribution du CPU à un processus est réalisée par un composant spécial du système d'exploitation, l'ordonnanceur (Scheduler). Le pseudo-parallélisme est réalisé par le changement rapide entre les processus, qui n'est généralement pas perceptible pour l'utilisateur ($< 50$ ms). Cela améliore la performance du système perçue au détriment de l'efficacité globale, car du temps CPU est nécessaire pour l'ordonnanceur.

### États des processus

Au cours de sa durée de vie, un processus traverse différents états.

Les états fondamentaux qu'un processus peut prendre sont :

- Prêt (Ready) : le processus est prêt à être exécuté et attend d'être attribué au CPU par l'ordonnanceur.
- En cours d'exécution (Running) : le processus est actuellement exécuté par le CPU.
- Bloqué (Waiting) : le processus attend un événement, par exemple la fin d'une opération E/S.

En plus de ces états principaux, il existe encore les états «Créé» (lors de la création du processus) et «Terminé» (à la fin du processus). Le passage entre ces états est piloté par le système d'exploitation et repose sur des décisions d'ordonnancement et des événements système. Un processus à l'état «Prêt» peut être sélectionné par l'ordonnanceur et passé à l'état «En cours d'exécution». Un processus en cours d'exécution peut être soit ramené à l'état «Prêt» par l'expiration d'une quantum de temps (Preemption), soit passer à l'état «Bloqué» par une opération bloquante. Dès que l'événement attendu se produit, un processus bloqué revient à l'état «Prêt».

:::image{src="../media/prozess-zustandsdiagramm.svg" alt="Diagramme d'états : Nouveau, Prêt, En cours d'exécution, Bloqué, Terminé avec les transitions" caption="Le modèle d'états d'un processus en un coup d'œil"}:::

### Création de processus

La création de nouveaux processus se fait en permanence dans les systèmes d'exploitation et pour diverses raisons. Les raisons principales comprennent l'initialisation du système au démarrage, au cours de laquelle des processus initiaux tels que des processus de premier plan pour les interactions utilisateur et des processus d'arrière-plan (démons ou services) sont lancés. D'autres occasions sont les appels système par des processus en cours, les exigences des utilisateurs par le lancement de programmes et l'initiation de travaux par lots dans les systèmes de traitement par lots. L'implémentation de la création de processus se fait généralement par un appel système.

:::quiz{src="02-03-prozessverwaltung.quiz.json"}:::
