---
title: Agencement typique d'un processus dans la mémoire centrale
chapter: 02-prozesse
lesson: 02-02-typisches-prozesslayout-im-hauptspeicher
order: 2
machine_translated: true
---
### Agencement typique d'un processus dans la mémoire centrale

Chaque processus se voit attribuer un espace d'adressage dans la mémoire centrale. Il s'agit typiquement d'un *espace d'adressage virtuel* (voir la section Mémoire virtuelle), qui prévoit pour chaque processus un espace d'adressage propre et complet. L'agencement d'un processus dans la mémoire centrale suit d'habitude une certaine structure, qui comprend différents segments.

Cette segmentation sert à une gestion efficace de la mémoire du processus et prend en charge des concepts importants tels que la protection des données et l'isolation de la mémoire entre différents processus. Nous reviendrons plus en détail sur la gestion de la mémoire dans le chapitre Gestion de la mémoire.

L'agencement typique d'un processus se compose des segments suivants :

- Code programme (segment Text/Code) : contient les instructions exécutables du programme, en lecture seule, mais en mémoire exécutable
- Données (segment Data) : comprend les variables globales et les données statiques, initialisées et non initialisées (segment BSS)
- Tas (segment Heap) : zone pour la mémoire allouée dynamiquement à l'exécution (`malloc()` et `free()`)
- Pile (segment Stack) : stocke les variables locales, les paramètres d'appel et de fonction et les adresses de retour, ainsi que les arguments de programme et les variables d'environnement
- Zones mappées en mémoire (Memory-mapped Regions) : zones dans lesquelles, par exemple, de grands fichiers ou des fonctions de bibliothèques peuvent être mappés

Le domaine du code programme est généralement en lecture seule, tandis que les autres segments sont à la fois lisibles et inscriptibles. De plus, selon l'architecture du processeur, des segments peuvent être marqués comme exécutables ou non exécutables. Cela peut augmenter la sécurité, car, par exemple, du code glissé dans la pile ne peut pas être exécuté (voir le chapitre [Aspects de sécurité](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

Le tas grandit, sur certaines architectures, des adresses basses vers les adresses hautes, tandis que la pile grandit dans la direction opposée (voir la figure Agencement typique de la mémoire pour les programmes C).

:::image{src="../media/prozesslayout.svg" alt="Agencement simplifié du processus : pile en haut, tas, données, code programme en bas" caption="Vue d'ensemble simplifiée de l'agencement du processus"}:::

:::image{src="images/Memory-Layout-of-C-Program.png" alt="Agencement typique de la mémoire pour les programmes C (source : https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)" caption="Agencement typique de la mémoire pour les programmes C (source : https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)"}:::

### Implémentation des processus : table des processus / bloc de contrôle du processus (PCB)

La gestion des processus par le système d'exploitation s'effectue au moyen de structures de données spéciales, en particulier la table des processus et le bloc de contrôle du processus (PCB). La table des processus contient, pour chaque processus actif, une entrée qui pointe vers le PCB correspondant. Le bloc de contrôle du processus est une structure de données complexe qui stocke toutes les informations pertinentes sur un processus.

Dans un système Unix typique, le PCB contient notamment les champs suivants :

- ID de processus (PID), PID du parent (PPID), ID d'utilisateur (UID), ID de groupe (GID)
- État du processus (Running, Ready, Blocked, etc.) et priorité
- Gestion de la mémoire (pointeurs vers les segments Text, Data, Stack, les Page Tables)
- Gestion des fichiers (File Descriptor Table, répertoire de travail, répertoire racine)
- Informations de contexte (contenu des registres lors du dernier changement de contexte, compteur de programme, pointeur de pile, état du FPU)
- Informations d'ordonnancement (quantum de temps, dernière heure d'exécution, temps CPU)
- Gestion des signaux (masques de signaux, signaux en attente)
- ID de groupe de processus
- Informations de comptabilisation (temps CPU, temps réel, durées des processus enfants)

:::quiz{src="02-02-typisches-prozesslayout-im-hauptspeicher.quiz.json"}:::
