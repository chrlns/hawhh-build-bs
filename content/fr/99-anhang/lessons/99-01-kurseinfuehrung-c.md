---
title: Introduction rapide au C
chapter: 99-anhang
lesson: 99-01-kurseinfuehrung-c
order: 1
machine_translated: true
---
## Aperçu

Malgré les efforts pour rendre le langage de programmation Rust adapté à la programmation système, le langage plus ancien C reste le langage de programmation le plus important pour la programmation système. C connaît relativement peu de mots-clés et un périmètre de langage réduit, mais c'est peut-être précisément pour cette raison qu'il est très puissant et polyvalent. Il lui manque en revanche l'élégance syntaxique des langages plus modernes.

Un programme C se compose d'au moins un fichier .c, éventuellement complété par des fichiers d'en-tête inclus au moyen d'instructions include. La bibliothèque standard met à disposition les déclarations de fonctions et les constantes dans les fichiers d'en-tête correspondants.

Avec

```c
#include <stdio.h>
```

on peut par exemple inclure le fichier d'en-tête pour les fonctions de l'entrée/sortie standard. Les instructions include se trouvent au début du fichier .c.

Viennent ensuite, le cas échéant, les déclarations et définitions de variables globales ou externes ; suit en revanche au minimum la définition d'une fonction main, qui sert de point d'entrée dans le programme.

Un programme HelloWorld :

```c
#include <stdio.h>

int main() {
    printf("Hello World\n");
    return 0;
}
```

## Types de données

C connaît des types de données pour les entiers et les nombres à virgule flottante, ainsi que pour les caractères et, avec une extension (C99) ou depuis C23, aussi pour les valeurs booléennes.

### Nombres entiers

Fondamentalement, C connaît le type entier (abrégé `int`) pour les nombres entiers.
La taille d'un `int` dépend du compilateur utilisé ou de l'architecture du processeur. Au minimum, `int` couvre 16 bits, généralement 32 bits ou parfois même 64 bits. La taille réelle est consignée dans la constante `INT_MAX` (définie dans `limits.h`).

### Nombres à virgule flottante

C connaît des nombres à virgule flottante à précision simple (`float` avec 32 bits) et à précision double (`double` avec 64 bits) selon la norme IEEE-754.

Dans le code, on peut utiliser les littéraux pour les deux types :

```c
float f = 3.14f;   // Einfache Genauigkeit
double d = 3.1415; // Doppelte Genauigkeit
```

### Caractères et chaînes de caractères

Comme type de caractère, on utilise `char`, qui a généralement une taille de 8 bits, parfois aussi de 16 bits. Les littéraux char sont placés entre apostrophes simples.

Exemple :

```c
	char c = 'A';
```

C ne connaît malheureusement pas de type de données chaîne propre pour les types caractères ; il faut donc utiliser un tableau de char, pour lequel au moins une chaîne peut être utilisée sous forme de littéral.

Exemple :

```c
const char* str = "Hallo Welt";
```

### Valeurs booléennes

Pendant longtemps, C n'a pas eu de type booléen ; on s'arrangeait en attribuant à une valeur numérique 0 (false) ou 1 (true). On pouvait même l'utiliser dans des branchements conditionnels :

Exemple :

```c
	int wahr = 1;
	if (wahr) { 
	//..
	}
```

Ceci s'avère toutefois source d'erreurs, de sorte qu'avec la norme C99 un fichier d'en-tête
`stdbool.h` a été mis à disposition, qui introduit un type de données `bool` avec les deux valeurs possibles `true` ou `false`.

Depuis la norme C23, ce fichier d'en-tête n'est plus nécessaire, car le type `bool` est désormais intégré nativement au langage.

### Tableaux

*[en cours]*

### Types définis par l'utilisateur

*[en cours]*

## Instructions

*[en cours]*

### Branchement conditionnel

*[en cours]*

### Boucle

*[en cours]*

## Fonctions

*[en cours]*
