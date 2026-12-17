---
title: Gestion des mémoires tampons
chapter: 03-synchronisation
lesson: 03-08-verwaltung-von-pufferspeichern
order: 8
machine_translated: true
---
### Gestion des mémoires tampons

Les sémaphores conviennent excellemment à la gestion des mémoires tampons, en particulier dans le problème du producteur/consommateur. On y utilise typiquement trois sémaphores :

- Un mutex S pour la synchronisation de l'accès au tampon
- Un sémaphore général B pour compter les emplacements de tampon occupés
- Un sémaphore général F pour compter les emplacements de tampon libres

Cette combinaison permet une gestion efficace et sûre du tampon, en coordonnant les producteurs et les consommateurs et en évitant les erreurs de débordement ou de sous-débordement.

**Problème du producteur/consommateur**

Le problème du producteur/consommateur est un exemple classique d'application des sémaphores. Il décrit une situation dans laquelle un ou plusieurs processus producteurs déposent des données dans un tampon commun, tandis qu'un ou plusieurs processus consommateurs retirent ces données du tampon. Le défi consiste à synchroniser l'accès au tampon et à garantir qu'aucun débordement (c.-à-d. trop d'éléments pour le tampon) ni aucun sous-débordement ne se produise.

La solution avec des sémaphores se présente typiquement comme suit :

```
// Initialisierung
mutex = 1; // Mutex für den Pufferzugriff
full = 0;  // Zähler für belegte Plätze
empty = n; // Zähler für freie Plätze, n = Puffergröße

// Erzeuger-Prozess
while (true) {
    item = produce_item();
    P(empty);
    P(mutex);
    insert_item(item);
    V(mutex);
    V(full);
}

// Verbraucher-Prozess
while (true) {
    P(full);
    P(mutex);
    item = remove_item();
    V(mutex);
    V(empty);
    consume_item(item);
}
```

Cette implémentation garantit que les producteurs et les consommateurs accèdent au tampon de manière coordonnée, sans que des conflits ni des pertes de données ne surviennent.

:::quiz{src="03-08-verwaltung-von-pufferspeichern.quiz.json"}:::
