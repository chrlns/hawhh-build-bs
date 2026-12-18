---
title: Sémaphores
chapter: 03-synchronisation
lesson: 03-07-semaphore
order: 7
machine_translated: true
---
Les sémaphores sont un concept de synchronisation des processus, introduit en 1965 par Edsger W. Dijkstra. Un sémaphore est un mécanisme de verrouillage qui bloque ou libère des processus selon certaines conditions. La structure de base d'un sémaphore se compose d'une variable compteur entière $S \geq 0$, d'une file d'attente pour les processus et de deux fonctions d'accès atomiques :

- P(S) (« Passer ») : tente d'obtenir l'autorisation de passer. Lorsque S == 0, le processus est placé dans la file d'attente ; sinon, S est décrémenté et le processus peut entrer.
- V(S) (« Quitter ») : signale la sortie de la section critique, incrémente S et réveille, le cas échéant, un processus en attente.

L'implémentation des sémaphores est typiquement effectuée par le système d'exploitation, la non-interruptibilité des opérations étant garantie par le support matériel (p. ex. par la commande « TestAndSet »).

### Sémaphores généraux

Les sémaphores généraux sont initialisés avec une valeur n > 0 et peuvent être utilisés pour gérer plusieurs ressources. Les opérations P(S) et V(S) sont définies comme suit :

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S--;

V(S): S++;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Les sémaphores généraux conviennent particulièrement bien à la gestion des mémoires tampons et au respect des conditions d'ordre, comme dans le problème du « producteur/consommateur ».

### Sémaphores binaires (Mutex)

Un sémaphore binaire, parfois aussi appelé mutex (Mutual Exclusion), est un cas particulier du sémaphore général, où S ne peut prendre que les valeurs 0 et 1. Il est typiquement utilisé pour l'exclusion mutuelle lors de l'accès à des ressources partagées. Les opérations sont similaires à celles des sémaphores généraux, mais S est défini directement à 1 lors de l'opération V :

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S = 0;

V(S): S = 1;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Les mutex sont souvent implémentés dans les langages de programmation ou dans des bibliothèques de threads comme pthreads.

Certes, un mutex est considéré comme un cas particulier d'un sémaphore, mais dans des bibliothèques comme pthreads, on trouve une différence décisive en pratique : les sémaphores peuvent généralement être utilisés par tout processus sans restriction. Chaque processus a le droit d'appeler P ou V. Un mutex ne peut généralement être déverrouillé que par le processus qui l'a également verrouillé.

:::quiz{src="03-07-semaphore.quiz.json"}:::
