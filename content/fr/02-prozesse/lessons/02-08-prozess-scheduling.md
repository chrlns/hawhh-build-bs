---
title: Ordonnancement des processus
chapter: 02-prozesse
lesson: 02-08-prozess-scheduling
order: 8
machine_translated: true
---
L'ordonnancement des processus est une tâche importante des systèmes d'exploitation, qui vise à répartir efficacement les ressources disponibles, en particulier le temps CPU, entre des processus concurrents. L'ordonnanceur de processus est le composant du système d'exploitation qui décide quel processus obtient le CPU, quand et pour combien de temps. Ces décisions ont une grande influence sur la performance globale et l'efficacité du système.

Les objectifs de l'ordonnancement des processus varient selon le type de système :

- Pour tous les systèmes : équité (fairness), application des politiques (policy enforcement) et équilibre (balance)
- Pour les systèmes de traitement par lots : maximisation du débit et minimisation du temps de rotation (turnaround)
- Pour les systèmes interactifs : minimisation du temps de réponse et garantie de la proportionnalité
- Pour les systèmes temps réel : respect des échéances (deadlines) et prévisibilité

Il est important de noter que, selon le «No Free Lunch Theorem» (Wolpert/Macready 1997), il n'existe pas d'algorithme d'ordonnancement universellement optimal qui convienne de manière égale à tous les cas d'application. Les stratégies d'ordonnancement doivent donc être adaptées aux exigences spécifiques du système respectif.

### Algorithmes d'ordonnancement

Dans cette section, nous examinons quelques algorithmes d'ordonnancement simples (voire historiques), afin d'avoir une idée de la manière dont les algorithmes fonctionnent et de quels problèmes fondamentaux ils doivent résoudre.

#### First-Come First-Served (FCFS)

L'algorithme FCFS est un algorithme d'ordonnancement simple et non-préemptif. Les processus sont simplement traités dans l'ordre de leur arrivée dans la Ready-Queue (file d'attente pour les processus prêts à calculer). Les gens connaissent cet algorithme au quotidien, par exemple en attendant à la caisse au supermarché. Bien que FCFS soit facile à implémenter, il a l'inconvénient que même les processus qui ne durent que peu de temps doivent peut-être longtemps attendre leur exécution s'ils se trouvent derrière un long processus dans la file. Cela peut conduire à une utilisation inefficace du CPU, en particulier si des processus intensifs en E/S suivent des processus intensifs en CPU, car, pendant le temps où le processus intensif en E/S attend du matériel, un autre processus pourrait calculer. Le débit global du temps de calcul est donc non seulement suboptimal ; en outre, les autres ressources matérielles ne sont pas exploitées de manière optimale.

#### Shortest Job First (SJF)

SJF est un algorithme non-préemptif qui sélectionne comme suivant le processus ayant le temps d'exécution estimé le plus court. Cette approche minimise le temps d'attente moyen pour un ensemble donné de processus. Cependant, SJF suppose que les temps d'exécution des processus sont connus à l'avance, ce qui n'est souvent pas le cas dans la pratique (typiquement seulement sur des systèmes de traitement par lots comme les grandes machines ; dans les systèmes temps réel, on utilise à la place la variante interruptible Shortest Remaining Time Next, voir la leçon suivante). De plus, il existe un risque que des processus avec un temps d'exécution long affament si constamment des travaux plus courts arrivent. SJF seul est donc presque jamais praticable, à moins que des règles, par exemple limitant le temps d'attente maximal, n'y soient opposées.

:::image{src="../media/scheduling-gantt.svg" alt="Diagramme de Gantt : FCFS avec un long temps d'attente en convoi par rapport à SJF avec les travaux courts d'abord" caption="Pourquoi SJF donne un temps d'attente moyen plus petit que FCFS (valeurs d'exemple)"}:::

:::quiz{src="02-08-prozess-scheduling.quiz.json"}:::
