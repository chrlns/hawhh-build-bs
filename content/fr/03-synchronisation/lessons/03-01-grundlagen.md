---
title: Introduction et bases
chapter: 03-synchronisation
lesson: 03-01-grundlagen
order: 1
machine_translated: true
---
## Aperçu

Dans les systèmes d'exploitation modernes, de nombreux processus s'exécutent simultanément et se disputent des ressources communes. Cette exécution concurrente soulève des défis considérables : comment réguler l'accès aux ressources partagées ? Comment éviter les problèmes qui peuvent naître d'un accès simultané ? Et que faire lorsqu'un conflit survient malgré tout ?

Ce chapitre traite des concepts et des mécanismes fondamentaux de la synchronisation des processus et des threads, ainsi que du problème des interblocages (Deadlocks). Nous commencerons par une introduction à la problématique et examinerons des concepts de base tels que les sections critiques et les race conditions. Ensuite, nous examinerons différentes approches de résolution, depuis des techniques simples comme l'attente active jusqu'aux concepts avancés tels que les sémaphores, les barrières et les moniteurs.

Un accent particulier est mis sur la mise en pratique de ces concepts dans les systèmes d'exploitation réels. Nous examinerons à la fois les mécanismes de synchronisation des systèmes basés sur UNIX et ceux de Windows. Nous aborderons ainsi des implémentations spécifiques comme les signaux, les pipes, la mémoire partagée et les files de messages.

Enfin, nous nous pencherons sur le thème des interblocages. Nous examinerons comment les interblocages se forment, quelles conditions doivent être réunies pour qu'ils surviennent et quelles stratégies existent pour les empêcher, les éviter ou les résoudre.

Dans les systèmes d'exploitation modernes, la gestion des processus et des threads concurrents constitue un défi central. La nécessité d'une synchronisation découle du fait que plusieurs processus ou threads se disputent simultanément des ressources communes ou doivent coopérer de manière coordonnée. Cela conduit à des scénarios complexes dans lesquels il faut garantir l'ordre correct des opérations et l'accès exclusif aux données partagées.

Les principaux problèmes traités par les mécanismes de synchronisation sont :

- Exclusion mutuelle (Mutual Exclusion) : garantir que seul un processus ou un thread accède à une ressource commune à un instant donné.
- Contrôle du déroulement en cas de dépendances : garantir que certaines opérations s'exécutent dans un ordre prédéfini.
- Communication entre processus : permettre un échange de données contrôlé entre processus ou threads.

Le défi consiste à résoudre ces problèmes efficacement, sans pénaliser les performances du système ni provoquer d'effets indésirables tels que des interblocages ou des livelocks.

### Sections critiques

Une section critique (critical section) est une zone de code dans laquelle un processus ou un thread accède à des ressources partagées. Pour préserver l'intégrité des données et éviter les incohérences, il faut s'assurer qu'à tout instant, au plus un processus se trouve dans une section critique.

:::image{src="../media/kritischer-abschnitt.svg" alt="Trois processus accèdent à une section critique par l'intermédiaire d'un point de synchronisation" caption="Section critique : la synchronisation veille à ce qu'un seul processus accède en même temps"}:::

:::quiz{src="03-01-grundlagen.quiz.json"}:::
