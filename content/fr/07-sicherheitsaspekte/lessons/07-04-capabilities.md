---
title: Capabilities
chapter: 07-sicherheitsaspekte
lesson: 07-04-capabilities
order: 4
machine_translated: true
---
### Capabilities

Les Capabilities représentent une approche alternative du contrôle d'accès, qui se distingue des ACL. Avec ce concept, les droits d'accès ne sont pas stockés par objet, mais par sujet (processus ou utilisateur). Chaque processus dispose d'une liste de Capabilities qui définissent ses opérations autorisées sur certains objets.

Un avantage essentiel des Capabilities réside dans leur efficacité à l'exécution. Comme un processus porte ses droits d'accès directement avec lui, aucun parcours coûteux des ACL n'est nécessaire. Cela peut conduire à des améliorations de performance considérables, en particulier dans les systèmes avec des vérifications d'accès fréquentes.

En outre, les Capabilities soutiennent très bien le principe de l'encapsulation des processus. Un processus ne peut accéder qu'aux objets pour lesquels il possède explicitement des Capabilities. Cela facilite l'implémentation du principe des moindres privilèges et peut augmenter la sécurité du système global.

Cependant, l'approche par Capabilities comporte aussi des défis. Un inconvénient essentiel est la difficulté de retirer ou de modifier des droits d'accès sur un objet déterminé. Comme les droits sont stockés de manière décentralisée chez les processus, un tel changement exige potentiellement le parcours et la mise à jour de tous les processus du système.

Malgré ces défis, les Capabilities trouvent une application dans différents systèmes d'exploitation modernes et architectures de sécurité, souvent en combinaison avec d'autres mécanismes de contrôle d'accès. Elles offrent en particulier dans les systèmes répartis et les architectures à micro-noyau des possibilités intéressantes pour l'implémentation d'un contrôle d'accès fin.

Le choix entre ACL et Capabilities — ou une combinaison des deux approches — dépend des exigences et des caractéristiques spécifiques du système respectif. Les systèmes d'exploitation modernes tendent à implémenter des frameworks flexibles qui prennent en charge différents mécanismes de contrôle d'accès et permettent ainsi une adaptation optimale à des exigences de sécurité différentes.

:::quiz{src="07-04-capabilities.quiz.json"}:::
