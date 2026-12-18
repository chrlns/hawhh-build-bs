---
title: Types de virtualisation
chapter: 08-virtualisierung
lesson: 08-02-typen
order: 2
machine_translated: true
---
### Hyperviseur de type 0

Un hyperviseur de type 0 est une implémentation basée sur le matériel, intégrée directement dans le micrologiciel (firmware) et non réalisée en tant que logiciel. Ce type d'hyperviseur permet de diviser un système en plusieurs systèmes virtuels avec des CPU dédiés, une mémoire vive séparée et des périphériques E/S propres.

### Hyperviseur de type 1

Un hyperviseur de type 1 s'exécute directement sur le matériel en mode noyau et implémente ses propres pilotes de périphériques. Il offre l'ordonnancement du CPU, la gestion de la mémoire et la gestion des E/S, et permet l'exécution de plusieurs systèmes d'exploitation invités qui ne s'aperçoivent pas qu'ils sont virtualisés.

### Hyperviseur de type 2

Un hyperviseur de type 2 s'exécute en tant que processus d'application sur le système d'exploitation hôte. Le système d'exploitation hôte ainsi que le système d'exploitation invité ignorent que la virtualisation a lieu. Ce type d'hyperviseur a tendance à avoir une performance globale moindre par rapport aux hyperviseurs de type 0 ou de type 1 et nécessite des privilèges d'administration pour utiliser les fonctions d'assistance matérielle.

:::image{src="../media/vmm-typen.svg" alt="Comparaison des couches : le type 1 (bare metal) avec un hyperviseur directement sur le matériel, le type 2 (hébergé) avec un hyperviseur en tant qu'application au-dessus du système d'exploitation hôte" caption="Hyperviseur de type 1 (bare metal) et hyperviseur de type 2 (hébergé) en comparaison"}:::

### Paravirtualisation

La paravirtualisation présente aux systèmes d'exploitation invités un système matériel similaire, mais non identique. Les systèmes d'exploitation invités doivent être adaptés spécialement pour fonctionner sur du matériel virtuel. Cette méthode utilise des abstractions de périphériques simples et efficaces ainsi que des tampons de mémoire partagés entre l'invité et le VMM.

### Programming-Environment Virtualization

Les langages de programmation tels que Java sont conçus de manière à s'exécuter dans un environnement virtuel sur mesure. La Java Virtual Machine (JVM) offre des méthodes spécifiques pour la gestion de la sécurité et la gestion de la mémoire, et permet l'exécution de programmes indépendante de la plateforme.

### Émulation

L'émulation est une méthode permettant d'exécuter des programmes sur une architecture matérielle différente de celle prévue à l'origine. Chaque instruction du système invité est traduite dans le langage du matériel cible. Cette méthode est lente et peut être environ 10 fois plus lente que l'exécution native.

### Conteneurs d'applications (Application Container)

Les conteneurs sont une méthode d'isolation d'applications à l'intérieur d'un système hôte. Ils sont plus légers que les autres méthodes de virtualisation et nécessitent moins de ressources système. Les conteneurs peuvent être démarrés et arrêtés rapidement, un peu comme des processus. Des exemples sont FreeBSD Jails, Solaris Zones et Linux LXC.

Des solutions de conteneurs similaires, encore plus légères, telles que Docker ou Podman, utilisent des méthodes de virtualisation similaires et permettent par exemple d'isoler efficacement du système hôte des services réseau tels que des serveurs web.

:::quiz{src="08-02-typen.quiz.json"}:::
