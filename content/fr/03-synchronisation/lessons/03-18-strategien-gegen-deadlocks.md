---
title: Stratégies contre les interblocages
chapter: 03-synchronisation
lesson: 03-18-strategien-gegen-deadlocks
order: 18
machine_translated: true
---
### Stratégies contre les interblocages

Il existe quatre stratégies principales face aux interblocages.

#### Empêchement des interblocages

Cette stratégie vise à rendre structurellement impossible au moins une des quatre conditions nécessaires aux interblocages :

- **Suppression de l'exclusion mutuelle :** cela n'est souvent pas possible, car de nombreuses ressources exigent un accès exclusif.
- **Empêchement du « Hold and Wait » :** les processus doivent demander toutes les ressources nécessaires en une seule fois. Cela peut conduire à une utilisation inefficace des ressources.
- **Introduction de la préemption :** les ressources peuvent être retirées de force à des processus. Cela n'est pas viable pour de nombreux types de ressources.
- **Évitement de l'attente circulaire :** les ressources sont demandées dans un ordre fixe. Cela peut limiter la flexibilité du système, mais c'est souvent la seule approche viable en programmation.

#### Évitement des interblocages

Avec cette stratégie, le système est surveillé en continu afin de garantir qu'il ne passe jamais dans un état non sûr qui pourrait conduire à un interblocage. Un algorithme connu pour cela est l'algorithme du banquier de Dijkstra :

- L'algorithme vérifie, à chaque demande de ressources, si l'attribution conduirait à un état non sûr.
- Un état est considéré comme sûr s'il existe un ordre dans lequel tous les processus peuvent satisfaire leurs demandes maximales de ressources et terminer.
- Les ressources ne sont attribuées que si l'état résultant est sûr.

L'algorithme du banquier exige toutefois une connaissance préalable des demandes maximales de ressources de tous les processus, ce qui n'est souvent pas disponible dans la pratique.

#### Détection et résolution des interblocages

Cette stratégie autorise la survenue d'interblocages, mais tente de les détecter et de les résoudre :

- **Détection :** le système est analysé périodiquement ou en cas de suspicion d'un interblocage, souvent à l'aide de graphes d'allocation de ressources ou de variantes de l'algorithme du banquier.
- **Résolution :** après la détection d'un interblocage, différentes mesures peuvent être prises :
  - Abandon d'un ou plusieurs processus impliqués
  - Retrait de force de ressources
  - Rollback de processus vers un état antérieur, sûr

#### Heuristiques des systèmes d'exploitation

Dans la pratique, de nombreux systèmes d'exploitation utilisent des approches heuristiques pour éviter les interblocages ou minimiser leurs effets :

- Limitation temporelle des occupations de ressources
- Priorisation des processus
- Utilisation de gestionnaires de ressources (p. ex. le spooling pour les imprimantes)
- Examen régulier et terminaison des processus bloqués depuis longtemps

Ces heuristiques n'offrent aucune garantie contre les interblocages, mais peuvent être efficaces dans de nombreux scénarios pratiques.

En résumé, le choix de la stratégie contre les interblocages dépend des exigences et des caractéristiques spécifiques du système. Si l'empêchement et l'évitement des interblocages peuvent être privilégiés dans les systèmes critiques pour la sécurité, dans de nombreuses applications générales, les approches heuristiques sont souvent plus viables grâce à leur flexibilité et à leur overhead plus faible.

:::quiz{src="03-18-strategien-gegen-deadlocks.quiz.json"}:::
