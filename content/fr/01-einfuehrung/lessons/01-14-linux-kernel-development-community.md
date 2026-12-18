---
title: Linux Kernel Development Community
chapter: 01-einfuehrung
lesson: 01-14-linux-kernel-development-community
order: 14
machine_translated: true
---
### Linux Kernel Development Community

L'un des aspects les plus remarquables de Linux à son époque est sa communauté de développement. Le processus de développement ouvert du noyau Linux est un exemple parfait de développement open source réussi et de collaboration répartie, et a dans l'ensemble dopé la communauté open source. Le système de gestion de versions Git est lui aussi né initialement pour le développement du noyau Linux (Linus Torvalds y était aussi pour quelque chose).

Les sources actuelles de Linux sont disponibles sous [https://www.kernel.org](https://www.kernel.org) et la communication de la communauté se fait principalement via la Linux Kernel Mailing List (lkml). La base de code est divisée en sous-systèmes, chaque sous-système ayant son propre mainteneur. Cette structure est organisée hiérarchiquement, avec Linus Torvalds au sommet en tant qu'instance de décision ultime pour les modifications du noyau.

Cette combinaison de puissance technique et de développement communautaire fait de Linux un objet d'étude intéressant pour toute personne qui s'occupe de systèmes d'exploitation. Il incarne bon nombre des principes et des concepts que nous discuterons ici et offre en même temps un aperçu pratique des défis et des solutions du développement moderne de systèmes d'exploitation. Pour nous, c'est assez de raison de faire à plusieurs reprises appel à Linux comme exemple pratique au cours du document.

:::info{title="Quel langage de programmation ?"}
La question de savoir dans quel langage de programmation les noyaux de systèmes d'exploitation sont créés peut être répondue assez rapidement : presque toujours en C, avec un peu d'assembleur.

Il existe des systèmes d'exploitation expérimentaux qui tentent, par exemple, d'intégrer Java dans le noyau, mais l'utilité pratique ici est douteuse. Plus intéressantes sont les approches qui utilisent le langage de programmation relativement nouveau Rust, qui est assez bien compatible avec les modules C. Linus Torvalds a annoncé qu'il accepterait du code Rust dans le noyau Linux.
Il est à présumer que Rust remplacera à long terme le langage C comme langage principal pour le développement système.
:::

:::quiz{src="01-14-linux-kernel-development-community.quiz.json"}:::
