---
title: Principes du logiciel d'E/S
chapter: 06-eingabeausgabe
lesson: 06-04-io-software
order: 4
machine_translated: true
---
Le logiciel d'entrée/sortie constitue une interface entre le matériel et les programmes d'application dans un système d'exploitation. Il abstrait la complexité du matériel sous-jacent et offre une interface unifiée aux programmes d'application, tout en garantissant une utilisation efficace des ressources.

### Objectifs et couches du logiciel d'entrée/sortie

Les objectifs primaires du logiciel d'entrée/sortie comprennent :

- La fourniture d'une interface unifiée vers le matériel, afin de simplifier la programmation
- Une gestion efficace des ressources et la possibilité d'accès parallèles
- La garantie d'aspects de sécurité
- L'optimisation de l'utilisation des périphériques tout en minimisant la charge des ressources centrales telles que le CPU et la mémoire

Le logiciel d'entrée/sortie est divisé en plusieurs couches, chaque couche remplissant des tâches spécifiques et s'appuyant sur les couches situées en dessous. Une architecture en couches typique pourrait être la suivante :

De bas en haut :
1. Niveau matériel (périphériques physiques et contrôleurs)
2. Gestionnaires d'interruption (Interrupt-Handler)
3. Pilotes de périphériques
4. Logiciel d'E/S indépendant des périphériques
5. Processus utilisateur et applications

:::image{src="../media/io-schichten.svg" alt="Modèle en couches du logiciel d'E/S : application, couche indépendante des périphériques, pilote de périphérique, contrôleur, périphérique physique" caption="Les couches du logiciel d'entrée/sortie de haut en bas"}:::

### Interruptions et leur traitement

Les interruptions sont des suspensions asynchrones du déroulement normal du programme du CPU et jouent un rôle central dans la gestion efficace des opérations E/S. Le déroulement d'un traitement d'interruption comprend typiquement les étapes suivantes :

1. Un périphérique signale une interruption via le Programmable Interrupt Controller (PIC).
2. Le CPU interrompt son exécution en cours et sauvegarde son état.
3. Le gestionnaire d'interruption correspondant est exécuté.
4. Une fois le traitement terminé, l'état du CPU est restauré.
5. L'exécution normale est poursuivie.

Les interruptions permettent au système d'exploitation de réagir rapidement aux événements, sans avoir constamment à interroger l'état des périphériques (polling).

### Pilotes de périphériques

Les pilotes de périphériques sont des composants logiciels spéciaux qui servent d'interface entre le système d'exploitation et des périphériques matériels spécifiques. Ils ont les tâches principales suivantes :

- Initialisation du périphérique E/S au démarrage du système
- Préparation et activation des opérations E/S
- Réaction aux interruptions de périphériques
- Gestion des erreurs

Les pilotes de périphériques peuvent être implémentés comme des processus distincts ou comme des fonctions internes du système d'exploitation. Leur intégration dans le système d'exploitation peut se faire par intégration dans le noyau, chargement au démarrage du système ou chargement dynamique à l'exécution.

Sous Linux, les pilotes de périphériques sont fréquemment implémentés comme des modules du noyau. Un tel module peut être chargé dans le noyau en cours d'exécution avec les commandes `insmod` ou `modprobe`.

### Concept d'E/S UNIX

Le concept d'E/S UNIX se caractérise par une simplicité et une cohérence relatives. Ses caractéristiques essentielles sont :

- Intégration de tous les périphériques dans le système de fichiers en tant que *special files* (dans le répertoire `/dev/`)
- Utilisation de fonctions standard telles que `open()`, `close()`, `read()`, `write()` pour l'accès aux périphériques
- Fonction supplémentaire `ioctl()` pour les opérations spécifiques aux périphériques
- Accès via des inœuds spéciaux avec des numéros majeurs et mineurs de périphérique (Major und Minor Device Numbers) pour identifier le type et l'instance du périphérique

:::quiz{src="06-04-io-software.quiz.json"}:::
