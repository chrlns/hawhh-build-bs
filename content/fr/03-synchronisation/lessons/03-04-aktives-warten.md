---
title: Attente active
chapter: 03-synchronisation
lesson: 03-04-aktives-warten
order: 4
machine_translated: true
---
L'attente active, également appelée « Busy Waiting », est une technique de synchronisation dans laquelle un processus vérifie continuellement l'état d'une condition jusqu'à ce qu'elle soit remplie. Pendant l'attente active, le processus consomme du temps CPU sans effectuer de travail productif. Cette méthode est typiquement utilisée dans des situations où l'on s'attend à ce que le temps d'attente soit très court, ou lorsqu'aucun autre mécanisme de synchronisation n'est disponible.

Le principe de base de l'attente active peut être illustré par une simple boucle :

```
while (!condition) {
    // Kontinuierliches Überprüfen der Bedingung
}
// Bedingung ist erfüllt, Fortfahren mit der Ausführung
// Verhindern, dass andere Prozesse die while-Schleife verlassen
condition = false;

.. // Anweisungen im kritischen Abschnitt

// Kritischen Abschnitt verlassen
condition = true;
```

Le point problématique du code ci-dessus est que la vérification de la condition dans la boucle while et l'entrée dans la section critique par l'affectation de la variable `condition` ne sont pas atomiques. Nous ne pouvons pas être sûrs qu'il n'y ait pas de changement de tâche entre les deux instructions, ni qu'un second processus n'exécute pas lui aussi ces mêmes instructions à ce moment précis.
Pour cela, soit nous avons besoin du support du matériel (voir la section Prise en charge matérielle : commande Test-and-Set), soit nous devons trouver une solution logicielle plus intelligente (voir la section Solutions logicielles pour l'attente active).

Bien que l'attente active puisse être utile dans certains scénarios, elle est souvent inefficiente, car elle utilise activement des ressources CPU. Dans Linux, l'attente active est utilisée au cœur du noyau en quelques endroits seulement, lorsqu'une technique de synchronisation plus avancée provoquerait trop d'overhead, par exemple lorsque le noyau n'a à attendre le changement de la condition que quelques cycles CPU.

:::quiz{src="03-04-aktives-warten.quiz.json"}:::
