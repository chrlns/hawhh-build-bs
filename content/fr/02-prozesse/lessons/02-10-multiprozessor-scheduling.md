---
title: Ordonnancement multiprocesseur
chapter: 02-prozesse
lesson: 02-10-multiprozessor-scheduling
order: 10
machine_translated: true
---
Les algorithmes d'ordonnancement examinés jusqu'à présent sont partis du principe que le CPU est une ressource unique, soit occupée, soit non occupée. Cela ne correspond toutefois généralement pas à la réalité, car aujourd'hui même les microcontrôleurs sont équipés de plusieurs cœurs CPU. Dans le cas le plus simple, il s'agit de deux cœurs CPU identiques ou plus, la ressource CPU étant donc multipliée. L'ordonnanceur doit désormais répartir les processus prêts à calculer sur plusieurs cœurs de manière à ce qu'ils soient uniformément chargés. Le cas échéant, les processus en cours doivent aussi être déplacés vers un autre cœur. Ce faisant, l'ordonnanceur doit également tenir compte de l'efficacité des caches du processeur, qui peuvent devenir invalides lors du déplacement vers un autre cœur. De plus, la consommation d'électricité (importante en particulier pour les appareils mobiles) et la chaleur résiduelle doivent être prises en compte, car cette dernière est de plus en plus souvent le facteur limitant la performance dans les systèmes informatiques.

Des CPU plus complexes pour systèmes de bureau ou appareils mobiles disposent de plusieurs types de cœurs CPU, par exemple des cœurs plus faibles qui consomment peu d'électricité et des cœurs puissants pour les exigences de performance maximales. Il s'agit donc bien d'un défi de faire coexister les exigences différentes sur des cœurs CPU hétérogènes.

### Multiprocessing symétrique (SMP)

*[en cours]*

### Partage de temps avec des files d'attente de priorité communes

Avec cette approche, le système utilise une seule Ready-Queue commune avec des files d'attente de priorité pour tous les CPU disponibles. Dès qu'un CPU se libère, lui est attribué le processus (ou thread) ayant la priorité la plus élevée dans la file commune.

Cette méthode offre l'avantage d'une implémentation simple et d'une bonne répartition de la charge, car tous les CPU peuvent accéder avec les mêmes droits au pool complet de processus disponibles. Cela peut toutefois conduire à des problèmes si les processus changent fréquemment entre différents CPU, ce qui peut nuire à l'efficacité du cache. Même dans les systèmes avec des cœurs CPU hétérogènes, une file d'attente commune est défavorable.

### Partage de temps avec des files d'attente de priorité propres

Contrairement à l'approche précédente, avec cette méthode chaque CPU dispose de ses propres files d'attente de priorité. Lors de la création, un processus (ou thread) est d'abord attribué à un CPU déterminé, typiquement à celui ayant la file d'attente la plus courte.

Un avantage essentiel de cette approche est l'amélioration de l'affinité avec le cache, car les processus sont généralement exécutés sur le même CPU et peuvent ainsi profiter de données déjà présentes dans le cache. Pour garantir une charge uniforme, il est permis à un CPU de «voler» des processus d'autres CPU (Work Stealing), si ses propres files d'attente sont complètement vides.
