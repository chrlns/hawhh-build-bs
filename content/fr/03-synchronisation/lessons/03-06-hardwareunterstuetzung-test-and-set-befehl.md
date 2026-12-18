---
title: Prise en charge matérielle : commande Test-and-Set
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
machine_translated: true
---
### Prise en charge matérielle : commande Test-and-Set

Pour améliorer l'efficacité de l'attente active et permettre des opérations atomiques, les processeurs modernes offrent des commandes matérielles spéciales telles que la commande « Test-and-Set ». Cette commande permet de vérifier et de définir une variable en une seule étape non interruptible.

La commande « Test-and-Set » peut être représentée en pseudocode comme suit (c'est-à-dire que le matériel l'implémente approximativement ainsi) :

```
boolean TestAndSet(int* i) {
    if (*i == 0) {
        *i = 1;
        return true;
    } else {
        return false;
    }
}
```

À l'aide de cette commande, un mécanisme de verrouillage simple peut être implémenté :

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

Cette implémentation garantit que seul un processus peut entrer dans la section critique à la fois.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::
