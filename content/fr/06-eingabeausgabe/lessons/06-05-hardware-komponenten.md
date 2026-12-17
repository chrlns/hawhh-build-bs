---
title: Remarques sur certains composants matériels
chapter: 06-eingabeausgabe
lesson: 06-05-hardware-komponenten
order: 5
machine_translated: true
---
L'examen de composants matériels spécifiques est important pour la compréhension des systèmes d'exploitation modernes, car ces composants influencent de manière décisive les performances et la fonctionnalité du système global. Dans cette section, nous nous occuperons des mémoires de masse fixes, des horloges et des timers, ainsi que des périphériques de sortie, et nous discuterons de leur importance pour les systèmes d'exploitation.

### Mémoires de masse fixes

Les mémoires de masse fixes forment l'épine dorsale du stockage persistant des données dans les systèmes informatiques. On peut les classer grossièrement en deux catégories : les disques durs mécaniques et les lectures à l'état solide (SSD).

#### Disques durs mécaniques

Les disques durs mécaniques, également connus sous le nom de Hard Disk Drives (HDD), reposent sur des disques magnétiques rotatifs. L'accès aux données s'effectue via des têtes de lecture/écriture mobiles, ce qui entraîne des temps d'accès et des débits de transmission caractéristiques, limités par la mécanique.

L'accès aux disques durs nécessite des algorithmes complexes qui doivent tenir compte de facteurs tels que la position de la piste, le numéro de secteur et les mouvements de la tête. Les systèmes d'exploitation implémentent souvent des algorithmes d'ordonnancement comme SCAN ou C-SCAN afin d'optimiser l'efficacité des accès aux disques durs.

#### Solid-State-Drives (SSD)

Les Solid-State-Drives représentent une génération plus récente de supports de stockage, fondés sur la technologie de flash. Contrairement aux HDD, les SSD n'ont pas de pièces mobiles, ce qui entraîne des temps d'accès nettement plus courts et des débits de transmission plus élevés.

Les SSD offrent un accès aléatoire aux données, ce qui simplifie l'implémentation des mécanismes d'accès. Cependant, ils posent de nouveaux défis au système d'exploitation, en particulier dans le domaine du wear leveling. Comme les cellules de mémoire des SSD présentent un nombre limité de cycles d'écriture, les algorithmes des contrôleurs doivent assurer une répartition homogène des écritures afin de maximiser la durée de vie du support.

### Horloges et timers

Les horloges et les timers sont d'une importance décisive pour les aspects suivants du système d'exploitation :

- Ordonnancement des processus : les tranches de temps des processus sont contrôlées par des timers.
- Gestion des temps d'attente sur les ressources matérielles
- Pilotage de la fréquence de rafraîchissement lors des sorties graphiques
- Synchronisation des processus et des threads
- Équilibrage des files d'attente dans le système

Les systèmes d'exploitation distinguent ici entre le temps absolu (heure système) et le temps relatif (intervalles de temps pour des opérations spécifiques).

#### Implémentation dans Linux

Dans le noyau Linux, le temps est mesuré principalement par l'interruption du timer système. Cette interruption est déclenchée à une fréquence fixe, appelée *tick rate*, et définie par la constante HZ. Les valeurs typiques de HZ se situent entre 100 et 1000 Hz, selon l'architecture et la configuration du système.

L'interruption du timer remplit plusieurs tâches importantes :

- Mise à jour de l'uptime du système et de l'horloge système
- Équilibrage des run queues sur les systèmes multiprocessus
- Vérification des tranches de temps des processus et initiation des changements de tâche
- Démarrage d'autres timers basés sur le logiciel
- Mise à jour des statistiques système

Le choix de la tick rate optimale est un compromis entre la précision de la mesure du temps et la surcharge système due aux interruptions fréquentes. Avec une tick rate élevée, les timers fonctionnent plus précisément et le système réagit de manière plus interactive aux entrées externes ; le débit global sera toutefois plus faible en raison de la surcharge d'interruptions plus élevée. Avec une tick rate basse, les timers deviennent de plus en plus imprécis et le système n'est plus aussi interactif. En revanche, le débit global sera plus élevé pour les processus intensifs en calcul.

:::quiz{src="06-05-hardware-komponenten.quiz.json"}:::
