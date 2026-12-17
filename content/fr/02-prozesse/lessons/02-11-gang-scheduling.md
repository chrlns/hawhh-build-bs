---
title: Gang-Scheduling
chapter: 02-prozesse
lesson: 02-11-gang-scheduling
order: 11
machine_translated: true
---
### Gang-Scheduling

Le Gang-Scheduling est une technique développée spécialement pour l'optimisation de threads qui communiquent fréquemment entre eux. Avec cette méthode, des threads liés sont considérés comme un groupe («gang») et ordonnancés ensemble.

L'objectif principal du Gang-Scheduling est de faire s'exécuter simultanément tous les membres d'un groupe sur différents CPU, tant que suffisamment de CPU sont disponibles. Cela signifie que tous les threads, sur tous les CPU concernés, commencent et terminent leurs quanta de temps de manière synchrone.

Le grand avantage de cette approche réside dans la réduction des temps d'attente lors de la communication inter-threads. Comme tous les threads d'un groupe sont actifs en même temps, ils n'ont pas besoin d'attendre que d'autres threads de leur groupe reçoivent du temps CPU. Cela peut augmenter considérablement l'efficacité des applications qui dépendent fortement de la communication entre threads.

Le Gang-Scheduling peut être particulièrement utile dans des environnements avec un traitement parallèle intensif, comme des calculs scientifiques ou certaines opérations de base de données. Du point de vue de l'efficacité du cache, cette méthode peut être suboptimale si les processus ne possèdent pas de cache commun (grand) et si les données partagées des threads doivent être maintenues synchrones dans différents caches de processeurs.

:::quiz{src="02-11-gang-scheduling.quiz.json"}:::
