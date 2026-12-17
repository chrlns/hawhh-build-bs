---
title: Priorités et groupes dans le CFS
chapter: 02-prozesse
lesson: 02-13-prioritaeten-und-gruppen-im-cfs
order: 13
machine_translated: true
---
### Priorités et groupes dans le CFS

Le CFS prend également en compte les priorités et implémente un concept de regroupement, afin de garantir une répartition équitable des ressources.

Les priorités sont mises en œuvre dans le CFS par une pondération du temps d'exécution virtuel. La formule pour la mise à jour du temps d'exécution virtuel (`vruntime`) est :

$$ \texttt{vruntime } += t \cdot ( \text{ Gewichtung basierend auf nice-Wert}) $$

Ainsi, un Nice-Wert bas (priorité plus élevée) entraîne une augmentation plus lente de la vruntime, tandis qu'un Nice-Wert élevé (priorité plus basse) entraîne une augmentation plus rapide. Cela a pour effet que les tasks à basse priorité migrent plus rapidement vers la droite dans l'arbre rouge-noir et sont donc sélectionnées plus rarement.

Le concept de groupes de tasks permet au CFS de garantir l'équité non seulement entre des tasks individuelles, mais aussi entre des groupes de tasks. Chaque groupe reçoit une valeur vruntime commune, qui est utilisée pour les décisions d'ordonnancement entre les groupes. À l'intérieur d'un groupe, c'est alors encore l'algorithme CFS qui est appliqué, afin de répartir équitablement le temps de calcul entre les membres du groupe.

Une propriété remarquable du CFS est sa bienveillance envers les processus intensifs en E/S. Comme de tels processus bloquent souvent et consomment moins de temps CPU, ils ont tendance à rester à gauche dans l'arbre rouge-noir et sont sélectionnés de façon prioritaire lorsqu'ils sont prêts à calculer. Cela conduit à une bonne réactivité du système pour des charges de travail intensives en E/S.

:::quiz{src="02-13-prioritaeten-und-gruppen-im-cfs.quiz.json"}:::
