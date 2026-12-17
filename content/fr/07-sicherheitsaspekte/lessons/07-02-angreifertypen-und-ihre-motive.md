---
title: Types d'assaillants et leurs motivations
chapter: 07-sicherheitsaspekte
lesson: 07-02-angreifertypen-und-ihre-motive
order: 2
machine_translated: true
---
### Types d'assaillants et leurs motivations

La diversité des assaillants potentiels et de leurs motivations constitue un défi particulier pour la sécurité des systèmes d'exploitation. Parmi les assaillants possibles, on compte :

- Acteurs criminels
- Organisations gouvernementales (par ex. armée ou services de renseignement)
- Entreprises
- Hackers (au sens de l'éthique du hacking)

Des intérêts financiers motivent souvent des acteurs criminels et, dans certains cas, aussi des entreprises. Des intérêts stratégiques sont souvent au premier plan dans les activités d'organisations gouvernementales et d'entreprises concurrentes. Des hackers au sens traditionnel de l'éthique du hacking peuvent être motivés par des défis intellectuels ou par le désir de révéler des failles.

### Défis de la construction de systèmes sûrs

Le développement de véritables systèmes informatiques sûrs constitue un défi immense. En théorie, il est certes possible de vérifier la correction des systèmes logiciels, mais en pratique, cela s'avère extrêmement coûteux et souvent irréalisable.

La complexité des systèmes informatiques modernes conduit à un comportement non déterministe, ce qui rend difficile la prédiction et le contrôle de tous les états possibles du système. De plus, la rétrocompatibilité exige souvent le maintien de composants plus anciens, potentiellement moins sûrs. L'effort immense qu'exigerait une vérification complète dépasse dans la plupart des cas les ressources disponibles.

Comme approche de solution pour ces défis, le concept de Trusted Computing Base (TCB) s'est établi. Ce concept vise à réduire au minimum la partie critique pour la sécurité d'un système et à l'implémenter et à la vérifier avec un soin particulier.

### Concept de la Trusted Computing Base

La Trusted Computing Base regroupe tous les composants d'un système informatique qui sont essentiels à sa sécurité. Elle comprend à la fois des éléments matériels et logiciels qui forment ensemble la base de l'application de la politique de sécurité du système.

L'objectif lors de l'implémentation d'une TCB est de maintenir l'étendue des composants critiques pour la sécurité aussi faible que possible. Cela facilite une vérification et une sécurisation approfondies de ces composants. La TCB comprend typiquement le noyau du système d'exploitation, des parties matérielles pertinentes pour la sécurité (comme par exemple des mécanismes de gestion de la mémoire) et des services de sécurité de base.

Un aspect essentiel de la TCB est que toutes les décisions de sécurité doivent être prises ou appliquées par ses composants. Chaque partie du système en dehors de la TCB est considérée comme potentiellement non sûre et ne doit avoir aucune influence sur les décisions critiques pour la sécurité.

L'implémentation d'une TCB efficace exige une planification et une conception soigneuses. Des interfaces claires entre la TCB et le reste du système doivent être définies, et l'intégrité de la TCB doit être garantie à tout moment. Dans les systèmes modernes, on utilise souvent des mécanismes de sécurité basés sur le matériel comme les Trusted Platform Modules (TPM), pour protéger et vérifier l'intégrité de la TCB.

:::quiz{src="07-02-angreifertypen-und-ihre-motive.quiz.json"}:::
