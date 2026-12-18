---
title: Structures de système d'exploitation
chapter: 01-einfuehrung
lesson: 01-09-strukturen
order: 9
machine_translated: true
---
La structure d'un système d'exploitation détermine de manière décisive sa performance, sa flexibilité, sa sécurité et sa maintenabilité. Au cours du développement des systèmes d'exploitation, différentes approches se sont constituées, chacune avec des avantages et des inconvénients spécifiques. Dans cette section, nous examinerons les structures de système d'exploitation les plus importantes et comparerons leurs propriétés.

### Systèmes monolithiques

Les systèmes monolithiques représentent l'approche traditionnelle de l'architecture de système d'exploitation. Dans cette structure, l'ensemble du système d'exploitation s'exécute comme « un seul programme » en mode noyau. Toutes les fonctions du système d'exploitation sont étroitement imbriquées les unes aux autres et partagent un espace d'adressage commun. Cela conduit à une communication très efficace entre les différentes parties du système, car les appels de fonctions peuvent avoir lieu directement et sans surcoût. Techniquement, toutes les parties du noyau sont linkées dans un seul programme.

Les premières versions d'Unix et le noyau Linux (bien que le noyau Linux moderne puisse être considéré comme un noyau hybride) sont des exemples de systèmes monolithiques. Le principal avantage de cette structure réside dans sa performance, car l'accès direct aux ressources matérielles et l'intégration étroite de toutes les composantes permettent une exécution rapide.

Cependant, cette structure entraîne aussi des inconvénients considérables. La complexité et les dépendances variées entre les fonctions rendent les systèmes monolithiques difficiles à maintenir et à étendre. Une erreur dans une partie du système peut potentiellement faire planter l'ensemble du système, ce qui nuit à la stabilité et à la fiabilité.

:::quiz{src="01-09-strukturen.quiz.json"}:::
