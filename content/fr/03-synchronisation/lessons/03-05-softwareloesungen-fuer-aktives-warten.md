---
title: Solutions logicielles pour l'attente active
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
machine_translated: true
---
### Solutions logicielles pour l'attente active

Il existe différentes solutions logicielles pour l'implémentation de l'attente active, qui tentent de satisfaire aux exigences fondamentales de l'exclusion mutuelle. Une solution connue est l'algorithme de Peterson, présenté en 1981 par Gary L. Peterson. Cet algorithme garantit l'exclusion mutuelle pour deux processus, sans avoir besoin de support matériel.

L'algorithme de Peterson utilise deux variables partagées :

- `turn` : une variable qui indique quel processus est le prochain à pouvoir entrer dans la section critique.
- `interested` : un tableau de booléens qui indique si un processus souhaite entrer dans la section critique. Pour deux processus P0 et P1, `interested[0]` représente P0 et `interested[1]` représente P1. La variable est parfois aussi appelée `flag`.

Voici le pseudocode de l'algorithme de Peterson pour deux processus :

```
// Variablen für einen kritischen Abschnitt
int turn;  // Initialisiert mit 0 oder 1
boolean interested[2];  // Beide auf false initialisiert

// Prozedur für Prozess Pi (i = 0 oder 1)
void enter_critical_section(int i) {
	int other = 1 - i;     // Index des anderen Prozesses
	interested[i] = true;  // Zeige Interesse am Betreten des kritischen Abschnitts
	turn = other;  // Setze turn auf den anderen Prozess
	while (turn != i && interested[other]) {  // Aktives Warten
		// Warte, bis entweder turn auf i gesetzt wird oder 
		// der andere Prozess nicht mehr interessiert ist
	}
}

void leave_critical_section(int i) {
	interested[i] = false;  // Zeige kein Interesse mehr
}
```

Pour expliquer brièvement (`interested` est parfois aussi appelé `flag`) : le processus Pi déclare d'abord son intérêt (`interested[i] = true`), puis cède la priorité à l'autre processus (`turn = 1 - i`). Tant que `turn != i` **et** que l'autre processus est intéressé, Pi reste dans la boucle (attente active). Dès que l'une des conditions n'est plus remplie, Pi entre dans la section critique ; en sortant, il remet `interested[i]` à `false`.

Un exemple avec P0 et P1 :

1. P0 appelle `enter_critical_section(0)` : `interested[0] = true`, `turn = 1`.
2. P1 appelle `enter_critical_section(1)` : `interested[1] = true`, `turn = 0`.
3. P0 vérifie : `turn` vaut maintenant 0 (P1 a mis turn sur P0), la condition de boucle `turn != 0` n'est donc pas remplie — P0 quitte la boucle et entre dans la section critique. P1 vérifie : `turn != 1` et `interested[0]` sont tous deux vrais, P1 attend activement.
4. P0 quitte la section : `interested[0] = false`. Ainsi, l'attente de P1 prend fin — P1 entre dans la section critique.

En raison de la vérification active fréquente des conditions, l'algorithme n'est pas efficace en ressources ; sur les systèmes sans support matériel pour la synchronisation, il peut toutefois être tout à fait utile.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::
