---
title: Concepts de système d'exploitation
chapter: 01-einfuehrung
lesson: 01-07-konzepte
order: 7
machine_translated: true
---
Les systèmes d'exploitation modernes reposent sur une série de concepts fondamentaux qui se sont développés au fil du temps. Ils forment la base des systèmes logiciels complexes que nous utilisons aujourd'hui. Dans cette section, nous examinerons plus de près les principaux composants d'un système d'exploitation et leurs fonctions.

### Composants du système d'exploitation

Un système d'exploitation moderne se compose de plusieurs composants qui collaborent pour gérer le matériel et fournir une interface aux programmes d'application. Les composants principaux comprennent le noyau, la shell, les pilotes et différents ordonnanceurs ou gestionnaires (Manager).

Le **noyau (Kernel)** forme la pièce maîtresse du système d'exploitation et opère en mode noyau privilégié avec un accès direct au matériel. Il est responsable de tâches fondamentales telles que la gestion des processus, la gestion de la mémoire et la coordination des opérations d'entrée et de sortie. Le noyau veille à ce que les différentes parties du système collaborent sans accroc et que les ressources soient utilisées de manière efficace.

:::info{title="Mode noyau et mode utilisateur"}
Le basculement entre le mode noyau et le mode utilisateur est la tâche du noyau. En mode noyau, le code exécuté a en principe un accès complet au matériel et peut influencer tous les aspects de l'exécution des programmes et de la gestion de la mémoire. Il est facile de comprendre que ce mode n'est pas destiné à l'exécution de programmes d'application. C'est le but du mode utilisateur.

Sur les CPU x86 (et aussi sur d'autres architectures), différents niveaux de protection de Ring 0 (le plus privilégié) à Ring 3 (le moins privilégié) sont à disposition. Théoriquement, le système d'exploitation pourrait utiliser ces quatre niveaux pour définir des classes de protection différentes pour les processus. Dans la pratique, tous les systèmes d'exploitation modernes n'utilisent que Ring 0 (pour le noyau) et Ring 3 (pour les programmes d'application). Le basculement entre ces niveaux coûte un peu de calcul en fonctionnement.
:::

La **shell** sert d'interface utilisateur et peut être soit graphique (GUI), soit basée sur des lignes (interpréteur de ligne de commande, console, voir l'image fish-shell). Elle reçoit les commandes de l'utilisateur, les interprète et démarre ou arrête des processus en conséquence. La shell joue un rôle décisif dans l'interaction entre l'utilisateur et le système et offre souvent des outils d'administration système et d'automatisation des tâches.

:::image{src="images/fish-shell" alt="Une shell textuelle" caption="Une shell textuelle"}:::

Les **pilotes (Treiber)** sont des composants logiciels spéciaux qui permettent la communication entre le système d'exploitation et un matériel spécifique. Ils abstraient la complexité des interfaces matérielles et mettent à la disposition du système d'exploitation une interface uniforme. Si le fabricant du matériel fournit le pilote, le système d'exploitation n'a pas à se soucier des détails individuels du matériel spécifique, mais peut utiliser une interface commune, p. ex. USB ou PCI.

Les **ordonnanceurs (Scheduler)** et différents **gestionnaires (Manager)** sont responsables de l'attribution efficace et de la gestion des ressources système telles que le temps CPU, la mémoire vive et les périphériques d'entrée/sortie. Ils jouent un rôle décisif dans la garantie de la performance et de la stabilité du système.

:::quiz{src="01-07-konzepte.quiz.json"}:::
