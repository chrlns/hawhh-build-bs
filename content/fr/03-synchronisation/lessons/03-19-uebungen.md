---
title: Exercices et problèmes
chapter: 03-synchronisation
lesson: 03-19-uebungen
order: 19
machine_translated: true
---
Exercices et problèmes sur le thème de la synchronisation :

1. Qu'est-ce qu'une section critique ?
2. Citez les six critères que doivent satisfaire les solutions d'exclusion mutuelle.
3. Expliquez la différence entre un sémaphore et un mutex.
4. Quelles sont les opérations de base d'un sémaphore ?

5. Expliquez le concept du spinlock et discutez de ses avantages et de ses inconvénients.
6. Décrivez le fonctionnement de la commande TestAndSet et son importance pour la synchronisation.
7. Comment fonctionne un moniteur et quels avantages offre-t-il par rapport aux sémaphores ?
8. Expliquez la différence entre l'envoi bloquant et l'envoi non bloquant dans le passage de messages.
9. Quelle est la différence entre l'adressage direct et l'adressage indirect dans le passage de messages ?

10. Implémentez en pseudocode une solution au problème du producteur/consommateur avec des sémaphores.
11. Expliquez le fonctionnement des barrières et implémentez une barrière avec un mutex en pseudocode.
12. Comparez les mécanismes de synchronisation dans UNIX et Windows. Quels points communs et quelles différences existe-t-il ?
13. Expliquez les quatre conditions nécessaires à un interblocage et donnez un exemple pour chaque condition.
14. Décrivez l'algorithme du banquier pour l'évitement des interblocages et discutez de son applicabilité pratique.

15. Concevez une solution au problème des philosophes à l'aide de moniteurs en Java. Expliquez comment votre solution empêche les interblocages.
16. Implémentez votre propre classe de sémaphore en Java à l'aide de primitives de synchronisation de bas niveau (p. ex. `wait()` et `notify()`).
17. Comparez les différentes stratégies de traitement des interblocages (empêchement, évitement, détection et résolution) quant à leurs avantages et inconvénients dans les systèmes réels.
18. Conceivez un protocole de synchronisation répartie dans un réseau d'ordinateurs, qui évite les interblocages et gère efficacement la latence réseau et les pannes.
19. Analysez les effets de différents mécanismes de synchronisation sur les performances et l'évolutivité des systèmes multicœurs. Proposez des optimisations pour les scénarios de synchronisation fréquents.

:::quiz{src="03-19-uebungen.quiz.json"}:::
