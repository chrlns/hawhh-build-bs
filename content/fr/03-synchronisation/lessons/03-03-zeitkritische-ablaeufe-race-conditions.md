---
title: Déroulements temporellement critiques (Race Conditions)
chapter: 03-synchronisation
lesson: 03-03-zeitkritische-ablaeufe-race-conditions
order: 3
machine_translated: true
---
### Déroulements temporellement critiques (Race Conditions)

Une *race condition* se produit lorsque le résultat d'une opération dépend de l'ordre temporel ou du timing d'autres événements non maîtrisables. Dans les environnements multiprocessus ou de multithreading, les race conditions peuvent conduire à un comportement imprévisible et à des incohérences de données.

Un exemple typique de race condition est l'incrémentation simultanée d'une variable partagée par plusieurs threads. Si l'opération n'est pas atomique, des résultats erronés peuvent survenir.

Un exemple :
Supposons que nous ayons un compte bancaire avec un solde de 100 euros. Deux personnes (processus), Alice et Bob, qui ont toutes deux accès au compte, tentent simultanément de retirer 50 euros.

Le retrait s'effectue en deux étapes :

1. Vérification du solde : si le solde est suffisant, le retrait est approuvé.
2. Mise à jour du solde : le solde est réduit du montant retiré.

Voici ce qui se passe alors :

- Alice vérifie le solde et voit que 100 euros sont disponibles. Elle approuve le retrait de 50 euros.
- Avant qu'Alice ne puisse mettre à jour le solde, Bob vérifie le solde et voit également 100 euros. Il approuve lui aussi le retrait de 50 euros.
- Alice met à jour le solde à 50 euros ($100 - 50 = 50$).
- Bob met à jour le solde à 50 euros ($100 - 50 = 50$), sans savoir qu'Alice a déjà retiré 50 euros.

Le résultat est que le solde s'élève maintenant à 50 euros, alors qu'au total 100 euros ont été retirés. C'est un exemple classique de race condition, dans lequel deux processus (Alice et Bob) accèdent simultanément à une ressource commune (le compte bancaire) et les résultats sont incohérents.

Pour éviter les race conditions, il faut utiliser des mécanismes de synchronisation tels que des verrous mutex, des sémaphores ou des opérations atomiques, que nous examinerons plus en détail plus tard. Ceux-ci garantissent que les sections critiques du code s'exécutent dans un ordre contrôlé et prévisible.

La détection et la correction des race conditions comptent parmi les plus grands défis du développement de systèmes concurrents. Les outils de développement modernes et les analyses statiques de code peuvent aider à identifier précocement les race conditions potentielles.

:::quiz{src="03-03-zeitkritische-ablaeufe-race-conditions.quiz.json"}:::
