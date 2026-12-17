---
title: Implémentation dans Unix et Windows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
machine_translated: true
---
### Implémentation dans Unix et Windows

L'implémentation de la mémoire virtuelle varie selon les systèmes d'exploitation ; voici, à titre d'exemple, les différences entre Unix et Windows, qui adoptent chacun des approches différentes.

Dans les systèmes basés sur Unix :

- Utilisation d'une stratégie de remplacement globale
- Recours à un « Page Daemon » qui vérifie périodiquement l'état de la mémoire et transfère des pages en mémoire secondaire au besoin
- Utilisation d'un algorithme de l'horloge modifié pour le remplacement des pages
- Implémentation d'un processus « Swapper » qui échange des processus entiers entre la mémoire et le stockage secondaire afin de réguler la pression mémoire

Dans Windows :

- Utilisation d'une stratégie de remplacement locale basée sur le modèle du *Working Set*
- Chaque processus a un Working Set minimal et maximal
- Recours à un « Balance Set Manager » qui vérifie périodiquement l'état du système
- Implémentation d'un « Working Set Manager » qui ajuste la taille des Working Sets des processus
- Combinaison des stratégies Working Set et Page Fault Frequency pour une allocation de mémoire adaptative

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::
