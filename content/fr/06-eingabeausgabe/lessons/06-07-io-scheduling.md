---
title: Ordonnancement E/S et optimisation
chapter: 06-eingabeausgabe
lesson: 06-07-io-scheduling
order: 7
machine_translated: true
---
La gestion efficace des opérations d'entrée et de sortie est un autre aspect des systèmes d'exploitation. L'ordonnancement et l'optimisation E/S visent à améliorer les performances du système global en minimisant la latence, en maximisant le débit et en optimisant l'utilisation des ressources.

### Principes de l'ordonnancement E/S

L'ordonnancement E/S concerne l'ordre dans lequel les requêtes d'entrée et de sortie sont traitées. Un ordonnanceur E/S efficace doit tenir compte de différents objectifs, souvent concurrents :

- Minimisation du temps de recherche (pour les disques durs mécaniques)
- Priorisation des requêtes critiques pour le temps
- Équité entre les différents processus
- Maximisation du débit global
- Respect des conditions de timing

### Algorithmes d'ordonnancement E/S

Il existe différents algorithmes pour l'ordonnancement E/S, qui sont utilisés selon le cas d'usage et les caractéristiques du matériel. Les approches classiques sont :

#### First-Come, First-Served (FCFS)

L'approche la plus simple traite les requêtes dans l'ordre de leur arrivée. Bien qu'équitable, FCFS peut conduire à des performances sous optimales, en particulier pour les disques durs mécaniques, car elle ne tient pas compte de la localité spatiale.

#### Shortest Seek Time First (SSTF)

Cet algorithme choisit la requête qui nécessite le temps de recherche le plus court depuis la position actuelle de la tête de lecture. SSTF peut augmenter le débit, mais comporte le risque de famine des requêtes concernant des secteurs éloignés.

#### SCAN (Elevator Algorithm)

L'algorithme SCAN déplace la tête de lecture dans une direction sur le disque et traite toutes les requêtes au passage, avant d'inverser la direction. Cela réduit le temps d'attente moyen et empêche la famine.

#### C-SCAN (Circular SCAN)

Une variation de SCAN, où la tête de lecture, après avoir atteint la piste la plus extrême, revient directement au début, sans traiter de requêtes sur le chemin de retour. Cela conduit à un temps d'attente plus régulier pour toutes les pistes.

### Techniques d'optimisation

Outre l'ordonnancement, il existe d'autres techniques pour optimiser les performances E/S :

#### Cache et tampons (caching et buffering)

En stockant temporairement dans la mémoire principale les données accédées fréquemment, on peut éviter les accès répétés à des supports de stockage plus lents. Le noyau Linux utilise par exemple un cache pour garder en RAM le contenu et les métadonnées des fichiers.

#### Read-Ahead et Write-Back

Les techniques de lecture anticipée (read-ahead) anticipent les accès en lecture futurs et chargent proactivement des données dans le cache. Le write-back retarde l'écriture sur le disque dur afin de regrouper plusieurs opérations d'écriture et de réduire le nombre d'opérations E/S physiques.

#### Regroupement et tri E/S (I/O-Merging et Sorting)

Les requêtes E/S voisines ou chevauchantes peuvent être regroupées afin de réduire le nombre d'accès physiques. Le tri range les requêtes selon leur position physique sur le support de stockage afin de minimiser le temps de recherche.

### Ordonnanceurs E/S de Linux

Le noyau Linux propose plusieurs ordonnanceurs E/S, sélectionnables selon la charge de travail et les caractéristiques du matériel :

- CFQ (Completely Fair Queuing) : répartit équitablement la bande passante E/S disponible entre tous les processus.
- Deadline : garantit une latence maximale pour les requêtes de lecture et d'écriture.
- NOOP : un ordonnanceur FIFO simple, utilisé principalement pour les Solid-State-Drives (SSD).

Le choix de l'ordonnanceur optimal dépend de facteurs tels que le type de support de stockage, la caractéristique de la charge de travail et les exigences des applications.

:::quiz{src="06-07-io-scheduling.quiz.json"}:::
