---
title: Exercices et questions
chapter: 02-prozesse
lesson: 02-15-uebungen
order: 15
machine_translated: true
---
Exercices sur le thème des processus :

1. Quelle est la différence entre un programme et un processus ?
2. Citez les trois états principaux d'un processus.
3. Qu'est-ce qu'un bloc de contrôle de processus (PCB) et quelles informations contient-il ?
4. Expliquez la différence entre un thread et un processus.
5. Qu'entend-on par «pseudo-parallélisme» chez les processus ?
6. Décrivez l'agencement typique d'un processus dans la mémoire centrale.
7. Expliquez le fonctionnement de l'appel système `fork()` dans Unix/Linux.
8. Quel est le but de l'appel système `exec()` et pourquoi le fork() seul ne suffit-il pas pour la création de processus ?
9. Quels avantages les threads offrent-ils par rapport aux processus ?
10. Expliquez la différence entre les Kernel-Level-Threads et les User-Level-Threads.
11. Comparez la création de processus dans Unix/Linux avec celle dans Windows.
12. Expliquez le concept du Multilevel-Feedback-Queueing dans l'ordonnancement.
13. Décrivez le fonctionnement de l'algorithme d'ordonnancement Round-Robin et discutez de ses avantages et inconvénients.
14. Comment fonctionne l'ordonnancement basé sur les priorités dans Windows ? Expliquez les différentes classes de priorité.
15. Expliquez le concept du Gang-Scheduling dans les systèmes multiprocesseurs.
16. Implémentez en Java un programme qui crée plusieurs threads et coordonne leur exécution. Utilisez les méthodes `sleep()`, `interrupt()` et join().
17. Expliquez le fonctionnement du Completely Fair Scheduler (CFS) dans Linux. Comment l'équité entre les processus y est-elle garantie ?
18. Comparez les différents algorithmes d'ordonnancement (FCFS, SJF, SRTF, Round-Robin, basé sur les priorités) quant à leur pertinence pour différents scénarios d'application (traitement par lots, systèmes interactifs, systèmes temps réel).
19. Concevez une méthode d'ordonnancement pour un système multiprocesseur qui garantisse à la fois une bonne répartition de la charge et une utilisation efficace du contenu du cache.
20. Analysez les effets de différentes tailles de quanta de temps dans l'ordonnancement Round-Robin sur la performance du système. Tenez compte du compromis (trade-off) entre le temps de réponse et l'overhead par changements de contexte.

:::quiz{src="02-15-uebungen.quiz.json"}:::
