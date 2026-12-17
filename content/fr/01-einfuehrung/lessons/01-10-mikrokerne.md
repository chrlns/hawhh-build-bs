---
title: Micro-noyaux
chapter: 01-einfuehrung
lesson: 01-10-mikrokerne
order: 10
machine_translated: true
---
### Micro-noyaux

En réaction aux inconvénients des systèmes monolithiques, l'approche micro-noyau s'est développée. Dans cette structure, le noyau ne contient que les fonctions minimales nécessaires, tandis que la majeure partie des services du système d'exploitation est externalisée dans le mode utilisateur.

Le micro-noyau est typiquement chargé des tâches de base telles que la gestion des processus, une communication inter-processus simple et une gestion de mémoire de base. D'autres services comme les systèmes de fichiers, les pilotes de périphériques et les protocoles réseau s'exécutent comme des processus séparés en mode utilisateur (ou dans un mode à droits réduits, par exemple Ring 1/2 dans l'architecture x86).

Cette structure modulaire offre plusieurs avantages. Elle améliore la stabilité du système, car une erreur dans un service ne compromet pas nécessairement l'ensemble du système. Par exemple, un service qui a planté peut être simplement redémarré par le noyau. Les services s'exécutent de manière séparée, un accès d'un service à un autre n'est possible que par le biais d'interfaces définies. De plus, la structure modulaire facilite l'extensibilité et la maintenabilité du système, car les composantes peuvent être remplacées ou mises à jour plus facilement.

Le prix de cette flexibilité est cependant, par comparaison avec le noyau monolithique, souvent une performance réduite en raison du surcoût provoqué par des changements de contexte fréquents (donc le basculement entre les programmes en cours d'exécution) et par la communication inter-processus (communication entre les programmes en cours d'exécution). Le basculement entre différents niveaux d'autorisation, p. ex. entre Ring 0 et Ring 3, était défavorable du point de vue de la performance dans les anciennes architectures de processeur, car dans de nombreux cas, ces changements exigeaient une invalidation des caches, afin que des données d'un niveau d'autorisation ne soient pas visibles par erreur dans un autre. Cela n'est aujourd'hui en règle générale plus nécessaire grâce au marquage (tagging) des lignes de cache (ARM 2009).

Des exemples connus de systèmes à micro-noyau sont MINIX[^fn1] ou GNU Hurd[^fn2].

### Modèle client-serveur

Le modèle client-serveur étend le concept du micro-noyau et convient particulièrement aux systèmes répartis et aux grands calculateurs en cluster. Dans cette structure, le système repose sur un micro-noyau, mais les services peuvent être fournis via un réseau.

Cette architecture permet une scalabilité et une flexibilité élevées, car les services peuvent être ajoutés ou supprimés dynamiquement et peuvent même être répartis sur plusieurs machines physiques. Elle convient particulièrement bien aux applications dans des environnements répartis et des scénarios de cloud computing.

Les difficultés de ce modèle résident dans la complexité de la communication et de la synchronisation entre les composantes réparties, ainsi que dans les latences définitivement plus élevées de la communication réseau.


[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/

:::quiz{src="01-10-mikrokerne.quiz.json"}:::
