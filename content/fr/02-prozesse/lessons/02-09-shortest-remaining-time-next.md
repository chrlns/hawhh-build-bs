---
title: Shortest Remaining Time Next
chapter: 02-prozesse
lesson: 02-09-shortest-remaining-time-next
order: 9
machine_translated: true
---
#### Shortest Remaining Time Next

Il s'agit d'une variante interruptible de l'algorithme SJF. Ici, le processus ayant le temps d'exécution restant le plus court est sélectionné. Lorsqu'un nouveau processus arrive, son temps d'exécution est comparé au temps restant du processus actuellement en cours. Si le temps du nouveau processus est plus court, le processus en cours est interrompu. Cet algorithme optimise le temps de réponse pour les processus courts, mais peut aussi conduire à la famine de processus plus longs.

#### Round-Robin

Round-Robin est un algorithme largement répandu pour les systèmes interactifs. À chaque processus est attribuée une quantum de temps fixe (Quantum). Lorsqu'elle expire, le processus est interrompu et déplacé à la fin de la Ready-Queue. Cette approche garantit l'équité et empêche la monopolisation du CPU par des processus individuels. Le choix optimal de la taille du Quantum est important : des quanta trop courts conduisent à un overhead excessif par changements de contexte fréquents, tandis que des quanta trop longs dégradent le temps de réponse (interactivité) pour les processus courts.

Round-Robin est souvent utilisé dans une variante ou l'autre, souvent en combinaison avec des classes de priorité.

:::info{title="Interruption des processus en cours"}
Comment le système d'exploitation interrompt-il un processus en cours ?
Ceci est possible avec une interruption de timer : le noyau programme le timer sur la longueur du quantum et le gestionnaire d'interruption du timer (interrupt handler) s'assure que l'ordonnanceur est appelé. L'ordonnanceur peut alors sélectionner le processus suivant.
Il faut bien sûr s'assurer que le processus en cours ne peut pas désactiver ou modifier les interruptions. En mode utilisateur (User Mode), cela lui est impossible.
:::

#### Ordonnancement basé sur les priorités

Avec cette approche, une priorité est attribuée à chaque processus. L'ordonnanceur sélectionne toujours le processus ayant la priorité la plus élevée. Les priorités peuvent être statiques (attribuées de façon fixe) ou dynamiques (adaptées pendant l'exécution), ou une combinaison des deux (priorité de base fixe avec une composante dynamique). Souvent, la méthode Round-Robin est appliquée à l'intérieur d'une classe de priorité. Une extension de ce concept est le Multilevel Feedback Queueing, où les processus peuvent changer entre différentes classes de priorité en fonction de leur comportement.

### Ordonnancement UNIX traditionnel

L'ordonnancement traditionnel UNIX repose sur un algorithme à feedback multiniveau (Multilevel-Feedback) avec Round-Robin à l'intérieur des classes de priorité individuelles. Les priorités sont recalculées régulièrement (typiquement une fois par seconde), en tenant compte de la consommation CPU, d'une valeur «Nice» et d'une priorité de base. Ce système favorise les processus interactifs et permet aux utilisateurs d'influencer la priorité de leurs processus en ajustant la valeur Nice.

### Ordonnancement Windows

Windows NT utilise également un système à feedback multiniveau avec 32 classes de priorité, divisées en deux catégories : «Temps réel» (16-31) et «Variable» (0-15). Le système ordonnance des threads plutôt que des processus. Dans la catégorie variable, les priorités sont adaptées dynamiquement, où la priorité d'un thread augmente lorsqu'il attend un événement, et diminue lorsqu'il consomme une quantum de temps entière. Windows offre en plus des APIs qui permettent aux développeurs de contrôler les priorités des processus et des threads.

:::quiz{src="02-09-shortest-remaining-time-next.quiz.json"}:::
