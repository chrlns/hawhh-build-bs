---
title: Le problème des philosophes
chapter: 03-synchronisation
lesson: 03-02-das-philosophenproblem
order: 2
machine_translated: true
---
### Le problème des philosophes

Le problème des philosophes, formulé pour la première fois par Edsger Dijkstra, est un exemple classique des problèmes de synchronisation en informatique. Il illustre les difficultés de l'attribution de ressources et de l'évitement des interblocages.

Le problème décrit une situation dans laquelle $n$ philosophes sont assis autour d'une table ronde. Chaque philosophe a devant lui une assiette de spaghetti et une fourchette entre lui et son voisin. Pour pouvoir manger, un philosophe a besoin de deux fourchettes. Les philosophes alternent entre la réflexion et le repas, et pour manger, ils doivent saisir les deux fourchettes voisines.

Le défi consiste à développer un algorithme qui permette à tous les philosophes de manger à tour de rôle, sans que des problèmes ne surviennent (p. ex. si tous saisissent simultanément la fourchette droite et attendent la gauche) ni que certains philosophes ne meurent de faim (c.-à-d. sans jamais obtenir la chance de manger).

*[en cours]*

### Exigences relatives aux solutions d'exclusion mutuelle

Des solutions efficaces d'exclusion mutuelle doivent satisfaire aux critères suivants :

1. *Exclusion mutuelle* : à aucun moment, il ne doit y avoir plus d'un processus dans la section critique.
2. *Progression* : les processus situés en dehors de la section critique ne doivent pas empêcher d'autres processus d'y entrer.
3. *Attente bornée* : aucun processus ne doit devoir attendre indéfiniment l'entrée dans la section critique.
4. *Performance* : la solution ne devrait pas pénaliser de manière excessive les performances du système.
5. *Équité* : tous les processus devraient avoir les mêmes chances d'entrer dans la section critique.
6. *Évolutivité* : la solution devrait fonctionner efficacement même avec un grand nombre de processus.
