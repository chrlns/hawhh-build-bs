---
title: Threads
chapter: 02-prozesse
lesson: 02-05-threads
order: 5
machine_translated: true
---
Les threads, également désignés comme «processus légers», représentent une autre abstraction dans les systèmes d'exploitation modernes. Un thread peut être défini comme un sous-processus indépendant s'exécutant à l'intérieur d'un processus normal (programme). Contrairement aux processus complets, tous les threads d'un processus partagent le même espace d'adressage, ce qui leur permet d'accéder à des variables et des ressources communes. Chaque thread possède son propre compteur de programme, sa propre pile ainsi que des informations d'état, ce qui est désigné comme un «fil d'exécution» propre (d'où aussi le terme *thread*).

### Différences entre processus et threads

Les threads présentent quelques avantages par rapport aux processus :

- Programmation simplifiée d'actions parallèles à l'intérieur d'un programme applicatif : dans de nombreux langages de programmation, il est plus simple de démarrer de nouveaux threads à l'intérieur du processus et de collaborer avec eux (par exemple la classe `Thread` en Java).
- Collaboration efficace via la mémoire commune du processus : comme tous les threads partagent l'espace d'adressage du processus parent, des variables peuvent par exemple être utilisées de manière commune. Même si des structures de synchronisation doivent être utilisées ici, ce type de coopération est plus efficace pour de nombreux problèmes que cela ne l'est au niveau des processus (par exemple via des pipes).
- Exécution accélérée d'actions parallèles grâce à une création et une terminaison de threads plus rapides par rapport aux processus : comme, lors de la création de threads, moins de zones mémoire (seulement la pile) doivent être réservées, la création de threads est souvent plus rapide que celle de nouveaux processus.
- Bascule plus rapide entre les threads d'un processus qu'entre différents processus : le changement de contexte entre les threads d'un processus réussit un peu plus rapidement, car, dans le processeur, il faut en gros seulement changer le compteur de programme, le pointeur de pile et les autres registres.

Bien que threads et processus représentent tous deux des unités d'exécution, il y a encore les aspects suivants à prendre en compte :

- Utilisation des ressources : un processus est un conteneur de ressources et peut contenir plusieurs threads. Les threads à l'intérieur d'un processus partagent ces ressources, y compris l'espace d'adressage, les fichiers ouverts et les ressources système.
- Isolation : les processus offrent une isolation plus forte, car une erreur dans un processus n'influence généralement pas directement d'autres processus. Pour les threads, une erreur dans un thread peut compromettre l'ensemble du processus.

Une analogie utile pour illustrer le rapport entre processus et threads est la comparaison avec une maison (processus) et ses habitants (threads). La maison met les installations (ressources) à disposition de ses habitants, tandis que les habitants les utilisent conjointement et agissent à l'intérieur de la maison.

:::quiz{src="02-05-threads.quiz.json"}:::
