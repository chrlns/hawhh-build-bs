---
title: Qu'est-ce qu'un système d'exploitation ?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
machine_translated: true
---
## Aperçu

Les systèmes d'exploitation forment le fondement des systèmes informatiques modernes et jouent à ce titre un rôle central dans la technologie de l'information. Ils agissent comme des intermédiaires souvent invisibles, comme interface entre le matériel d'un ordinateur et les programmes d'application qui y sont exécutés. Dans ce chapitre introductif, nous explorerons les concepts, les fonctions et les structures fondamentaux des systèmes d'exploitation, en particulier des noyaux de systèmes d'exploitation (Kernel).

Nous commencerons par examiner la question *Qu'est-ce qu'un système d'exploitation ?* afin de développer une compréhension des tâches et de l'importance de ce logiciel complexe. Ensuite, nous jetterons un regard sur l'histoire des systèmes d'exploitation, véritablement fascinante, qui est étroitement liée au développement de la technologie informatique.

Nous découvrirons également différentes structures (ou architectures) de noyaux de systèmes d'exploitation, des systèmes monolithiques jusqu'aux micro-noyaux.

Enfin, nous nous occuperons dans ce chapitre des bases de Linux, l'un des noyaux de systèmes d'exploitation les plus importants et des plus répandus d'aujourd'hui. Cela non seulement approfondira notre compréhension de l'application pratique des concepts de systèmes d'exploitation, mais créera aussi une base pour les travaux pratiques.

Dans la suite de ce document, nous traiterons des concepts fondamentaux qui sous-tendent tous les systèmes d'exploitation modernes. Cela comprend des sujets tels que la gestion des processus, la gestion de la mémoire, les systèmes de fichiers, les aspects de sécurité et la virtualisation.

:::info{title="Remarques sur l'implémentation de systèmes d'exploitation"}
Ce document n'est pas un guide d'implémentation pour un nouveau système d'exploitation. Néanmoins, il est assurément intéressant de regarder sous le capot des systèmes d'exploitation. Nous le ferons au cours du document, littéralement dans le cadre de ces encadrés, lorsque le sujet le permettra.
:::

:::try{title="Remarques sur la pratique"}
Au cours du document, il y a par-ci par-là des choses pratiques que l'on peut essayer directement. Je les présente dans ces encadrés.

Lorsque des commandes shell sont indiquées, faites attention au premier caractère :
`# Dies ist ein Befehl, der root-Rechte erfordert` et
`$ dies ist ein Befehl, der nur normale Benutzerrechte erfordert`.
:::

Sans doute chaque personne qui a utilisé un appareil technique non trivial est-elle déjà entrée en contact avec un système d'exploitation et se fait-elle peut-être déjà une certaine idée de celui-ci. C'est assez de raison pour que nous examinions de plus près une définition et les domaines de tâches des systèmes d'exploitation.

### Définition et tâches

Un système d'exploitation est un logiciel complexe qui agit comme interface entre le matériel d'un ordinateur et les programmes d'application (Tanenbaum/Woodhull 2006, p. 4 et s. ; Tanenbaum 1995, p. 5 et s.). La complexité n'est pas une condition nécessaire pour un système d'exploitation, mais résulte des tâches centrales qu'il doit remplir :

- Initialisation et gestion ou organisation des ressources matérielles
- Fourniture d'une interface uniforme pour les programmes d'application
- Coordination de processus (applications) s'exécutant simultanément
- Garantie de la sécurité du système et de la protection des données

Le système d'exploitation forme ainsi la couche logicielle de base qui permet le fonctionnement d'un ordinateur et qui contrôle l'exécution des applications et des tâches.

:::quiz{src="01-01-was-ist-ein-betriebssystem.quiz.json"}:::
