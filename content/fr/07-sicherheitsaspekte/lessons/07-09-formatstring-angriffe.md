---
title: Attaques par chaîne de formatage
chapter: 07-sicherheitsaspekte
lesson: 07-09-formatstring-angriffe
order: 9
machine_translated: true
---
### Attaques par chaîne de formatage

Les attaques par chaîne de formatage exploitent des failles dans l'implémentation de fonctions comme `printf`. Si une chaîne de formatage contrôlée par l'utilisateur est transmise directement à une telle fonction, un assaillant peut utiliser des spécificateurs de format spéciaux comme `\%n` pour écraser des emplacements mémoire quelconques.

Ce type d'attaque est particulièrement vicieux, car il se passe de débordement de tampon et est souvent plus difficile à détecter. Une manipulation soigneuse des chaînes de formatage et l'utilisation d'alternatives sûres comme `snprintf` sont des contre-mesures importantes.

### Pointers pendants (Dangling Pointers)

Les pointers pendants apparaissent lorsqu'un pointeur référence une zone mémoire qui a déjà été libérée. Si cette zone mémoire est plus tard réallouée et remplie de données, le pointeur pendant peut être utilisé pour accéder à ces nouvelles données ou les manipuler.

Ce type de faille peut conduire à des erreurs subtiles et difficiles à trouver, qui peuvent être exploitées par des assaillants. Une gestion mémoire soigneuse et l'utilisation de techniques comme la mise à zéro des pointeurs après la libération peuvent aider à éviter de tels problèmes.

### Attaques par injection de commandes

Les attaques par injection de commandes se produisent lorsque des entrées non fiables sont intégrées directement dans des commandes système. Un exemple classique est l'utilisation de la fonction `system()` en C avec des entrées définies par l'utilisateur.

Par exemple, un programme qui copie des fichiers pourrait être implémenté comme suit :

```c
system("cp file1 file2");
```

Si un assaillant obtient le contrôle sur l'entrée, il pourrait insérer des commandes malveillantes :

```c
system("cp file1 file2; rm -rf /");
```

Cela exécuterait non seulement la fonction de copie prévue, mais essaierait aussi de supprimer l'ensemble du système de fichiers.

Pour empêcher de telles attaques, les développeurs ne devraient jamais intégrer des entrées utilisateur non vérifiées directement dans des commandes système. Au lieu de cela, ils devraient utiliser des API sûres qui permettent une séparation claire entre commandes et données.

En résumé, l'exploitation de vulnérabilités est un domaine complexe et en constante évolution. Les systèmes d'exploitation modernes implémentent une grande variété de mécanismes de protection pour rendre ces attaques plus difficiles. Néanmoins, la vigilance des développeurs et des administrateurs système reste décisive pour protéger les systèmes contre de nouvelles techniques d'attaque en constante évolution.

:::quiz{src="07-09-formatstring-angriffe.quiz.json"}:::
