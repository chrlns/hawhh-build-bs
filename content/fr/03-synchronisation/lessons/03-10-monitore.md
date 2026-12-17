---
title: Moniteurs
chapter: 03-synchronisation
lesson: 03-10-monitore
order: 10
machine_translated: true
---
Les moniteurs sont un concept de synchronisation introduit de manière indépendante par Per Brinch Hansen (1973) et C.A.R. Hoare (1974). Un moniteur encapsule des données partagées et les opérations qui accèdent à ces données dans un module. Le concept de base d'un moniteur est que, à tout instant, un seul thread peut être actif à l'intérieur du moniteur, ce qui garantit automatiquement l'exclusion mutuelle.

Les principaux avantages des moniteurs sont :

- Simplification de la programmation de la synchronisation par l'encapsulation de la logique de synchronisation
- Garantie automatique de l'exclusion mutuelle
- Plus haut niveau d'abstraction par rapport aux mécanismes de synchronisation de plus bas niveau comme les sémaphores

En plus des méthodes synchronisées, les moniteurs offrent également des variables de condition, qui permettent aux threads d'attendre certaines conditions et de notifier d'autres threads lorsque ces conditions sont remplies.

### Moniteurs en Java

En Java, le concept de moniteur est directement intégré au langage. Chaque objet Java possède implicitement un moniteur, qui peut être activé par le mot-clé « synchronized ». L'utilisation des moniteurs en Java se fait de deux manières :

1. Méthodes synchronisées : en plaçant le mot-clé « synchronized » devant une déclaration de méthode, l'ensemble du corps de la méthode (ainsi que toutes les autres méthodes synchronisées correspondantes de la classe) devient une section critique.
2. Blocs synchronisés : en utilisant un bloc « synchronized » à l'intérieur d'une méthode, un passage de code déterminé peut être défini comme zone critique.

Exemple d'une méthode synchronisée :

```java
public synchronized void criticalSection() {
    // Kritischer Abschnitt
}
```

Exemple d'un bloc synchronisé :

```java
public void someMethod() {
    synchronized(this) {
        // Kritischer Abschnitt
    }
}
```

Dans la très grande majorité des cas, la deuxième variante avec des blocs synchronisés est à préférer pour des raisons de performances.

### Exclusion mutuelle avec des moniteurs

L'exclusion mutuelle est imposée automatiquement dans les moniteurs. Lorsqu'un thread entre dans une méthode synchronisée ou un bloc synchronisé, il acquiert le verrou du moniteur de l'objet correspondant. D'autres threads qui tentent d'entrer dans des méthodes ou des blocs synchronisés du même objet sont bloqués et placés dans la file d'attente du moniteur, jusqu'à ce que le premier thread quitte le moniteur.

### Conditions d'ordre dans les moniteurs

Pour des scénarios de synchronisation plus complexes, dans lesquels les threads doivent attendre certaines conditions, les moniteurs en Java offrent les méthodes `wait()`, `notify()` et `notifyAll()`. Ces méthodes permettent aux threads d'attendre à l'intérieur d'un moniteur et de notifier d'autres threads :

- `wait()` : un thread libère le moniteur et attend d'être notifié par un autre thread.
- `notify()` : réveille un seul thread en attente.
- `notifyAll()` : réveille tous les threads en attente.

Ces méthodes doivent toujours être appelées dans un contexte synchronisé.

De plus, le paquet `java.util.concurrent` offre des mécanismes de synchronisation avancés tels que `ReentrantLock` et `Condition`, qui permettent un contrôle plus fin de la synchronisation.

:::quiz{src="03-10-monitore.quiz.json"}:::
