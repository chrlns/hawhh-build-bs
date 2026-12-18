---
title: Calcul d'adresses
chapter: 04-speicherverwaltung
lesson: 04-02-adressberechnung
order: 2
machine_translated: true
---
### Calcul d'adresses

Dans le calcul d'adresses, on distingue les adresses logiques (virtuelles) et les adresses physiques. Les adresses logiques sont des références à des emplacements mémoire, sans que leur adresse réelle en mémoire principale soit connue. Une traduction en adresses physiques doit être effectuée par le système (système d'exploitation ou matériel). Les adresses physiques, en revanche, sont les adresses absolues des emplacements mémoire dans la mémoire principale réelle.

La conversion dynamique des adresses à l'exécution est une tâche centrale de la Memory Management Unit (MMU), qui est devenue dans la plupart des systèmes informatiques une partie du CPU. Elle traduit les adresses logiques en adresses réelles de la mémoire principale.

Une méthode *historique* de conversion d'adresses utilisait des registres base et limite. Le registre de base contient l'adresse de départ de la zone mémoire du processus. L'adresse réelle est calculée en additionnant l'adresse logique à la valeur du registre de base. Le registre de limite définit l'adresse de fin de la zone mémoire du processus et sert à la vérification des violations de protection.

Le processus de compilation, d'édition de liens et de chargement d'un programme dans la mémoire principale illustre les différentes étapes du calcul d'adresses. Le compilateur génère d'abord des adresses logiques pour les différents modules du programme. L'éditeur de liens regroupe ces modules et génère un espace d'adresses logique unifié. Ce n'est qu'au chargement du programme que les adresses logiques sont mappées sur des adresses réelles de la mémoire principale par fixation du registre de base.
Ces méthodes relativement simples ont été remplacées par le concept de mémoire virtuelle.

### Méthodes simples d'allocation et de libération

Il existe différentes méthodes (historiques en partie) d'allocation et de libération de la mémoire principale. Dans le partitionnement fixe, la mémoire principale est divisée en un nombre fixe de partitions. Chaque processus occupe exactement une partition. Cela permet une gestion simple, mais conduit souvent à une utilisation inefficace de la mémoire due au gaspillage interne. Il existe des variantes avec une taille de partition homogène ou différente.

Le partitionnement dynamique est plus flexible. Ici, des partitions en nombre et en taille variables sont adaptées aux processus. Cela permet une utilisation plus efficace de la mémoire, mais exige des algorithmes de gestion plus complexes. Les principales stratégies de placement sont First-Fit (première partition correspondante), Next-Fit (partition correspondante suivante à partir de la dernière allocation) et Best-Fit (partition avec le moins de gaspillage).

*[en cours]*

### Aspects d'implémentation

L'implémentation de la gestion de la mémoire utilise différentes techniques. Une possibilité est l'utilisation de bitmap, où chaque unité de mémoire est associée à un bit indiquant son état d'occupation. Cela permet une représentation compacte, mais complique la recherche de zones libres contiguës.

Une implémentation alternative utilise des listes chaînées (« listes de zones libres »). Dans une liste doublement chaînée, l'adresse de début et la longueur de chaque zone de mémoire libre sont stockées. Cela facilite la gestion de zones libres contiguës, mais exige davantage de travail de gestion lors des modifications.

*[en cours]*

Un aspect important de la gestion de la mémoire est l'échange de processus (swapping). Si tous les processus ne peuvent pas être maintenus simultanément en mémoire principale, des mécanismes d'échange temporaire vers la mémoire secondaire doivent être implémentés (swapping).

La méthode la plus avancée (et aujourd'hui la plus courante) est la mémoire virtuelle, qui permet une répartition et un échange automatiques de parties de processus, transparents pour le programmeur.
