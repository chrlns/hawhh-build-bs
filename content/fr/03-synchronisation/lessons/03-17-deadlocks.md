---
title: Interblocages
chapter: 03-synchronisation
lesson: 03-17-deadlocks
order: 17
machine_translated: true
---
Un interblocage, également appelé deadlock, est un état d'un système à plusieurs processus dans lequel un ensemble de processus (au moins deux) est bloqué et chaque processus attend un événement que seul un autre processus de cet ensemble peut déclencher. Cet état conduit à un blocage du système, car aucun des processus impliqués ne peut progresser.

Un exemple classique d'interblocage est le déjà mentionné « problème des philosophes ».

Un autre exemple est l'« interblocage de ressources » dans les systèmes d'exploitation :

```
Prozess P1:              Prozess P2:
Drucker.P                Scanner.P
Scanner.P                Drucker.P
Aufgabe bearbeiten       Aufgabe bearbeiten
Drucker.V                Scanner.V
Scanner.V                Drucker.V
```

Si P1 occupe l'imprimante et P2 le scanner, les deux processus attendent chacun la ressource de l'autre et ne peuvent pas continuer.

### Conditions nécessaires aux interblocages

Pour qu'un interblocage survienne, quatre conditions doivent être réunies simultanément (Coffman/Elphick/Shoshani 1971) :

1. **Exclusion mutuelle (Mutual Exclusion) :** au moins une ressource doit être utilisée de manière exclusive par chaque processus impliqué.
2. **Détention et attente (Hold and Wait) :** les processus détiennent déjà des ressources tout en attendant d'autres.
3. **Non-préemption (No Preemption) :** les ressources ne peuvent pas être retirées de force à un processus.
4. **Attente circulaire (Circular Wait) :** il existe une chaîne circulaire de processus, dans laquelle chacun attend une ressource qui est détenue par le processus suivant de la chaîne.

Ces conditions, également connues sous le nom de conditions de Coffman, sont nécessaires, mais non suffisantes pour la survenue d'un interblocage. Cela signifie qu'un interblocage ne peut survenir que si les quatre conditions sont réunies, mais sa survenue n'est pas obligatoire, même si toutes les conditions sont réunies.

:::image{src="../media/deadlock-bedingungen.svg" alt="Les quatre conditions de Coffman : exclusion mutuelle, détention et attente, non-préemption, attente circulaire" caption="Les quatre conditions de Coffman — un interblocage exige toutes à la fois"}:::

:::quiz{src="03-17-deadlocks.quiz.json"}:::
