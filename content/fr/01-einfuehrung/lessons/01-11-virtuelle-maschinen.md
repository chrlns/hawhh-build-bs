---
title: Machines virtuelles
chapter: 01-einfuehrung
lesson: 01-11-virtuelle-maschinen
order: 11
machine_translated: true
---
### Machines virtuelles

Les machines virtuelles offrent un niveau d'abstraction au-dessus du matériel physique et permettent l'exécution simultanée de plusieurs systèmes d'exploitation sur un hôte physique. Un hyperviseur (ou Virtual Machine Monitor) gère l'attribution des ressources entre les différentes machines virtuelles.

Cette approche offre des avantages considérables en matière d'isolation et d'utilisation des ressources. Différents systèmes d'exploitation peuvent s'exécuter côte à côte sur le même matériel, sans se influencer mutuellement. Cela est particulièrement utile dans les environnements de serveurs, où cela permet une consolidation efficace des ressources.

Les difficultés des machines virtuelles résident dans le surcoût dû à la couche d'abstraction supplémentaire ainsi que dans la gestion complexe des ressources et l'ordonnancement par l'hyperviseur. Nous consacrerons le thème de la virtualisation au [Chapitre 8 : virtualisation](../../pages/08-virtualisierung/08-01-vorteile.html).

### Approches hybrides

Dans la pratique, de nombreux systèmes d'exploitation modernes utilisent des approches hybrides qui combinent les propriétés de différentes structures. Le noyau Linux, par exemple, bien que conçu à l'origine de manière monolithique, a repris avec l'introduction de modules noyau chargeables quelques propriétés d'un système modulaire.

Windows NT et macOS (Darwin) sont d'autres exemples de noyaux hybrides qui tentent d'utiliser les avantages de différentes approches. Ils combinent un petit noyau avec des services supplémentaires qui s'exécutent en partie en mode noyau et en partie en mode utilisateur.

Ces approches hybrides visent un compromis entre performance, flexibilité et maintenabilité. Elles permettent d'utiliser les avantages de différentes structures tout en minimisant simultanément leurs inconvénients respectifs.

Le choix de la structure du système d'exploitation dépend de différents facteurs, notamment la plateforme cible, les exigences de performance et la flexibilité souhaitée. Chaque approche a ses forces et ses faiblesses spécifiques.
Un système d'exploitation pour un système informatique défini de façon fixe, p. ex. un embedded design, peut-être avec peu de ressources, sera peut-être exploité de manière plus sensée avec un noyau monolithique défini de façon fixe qu'avec un micro-noyau flexible mais plus complexe.

:::quiz{src="01-11-virtuelle-maschinen.quiz.json"}:::
