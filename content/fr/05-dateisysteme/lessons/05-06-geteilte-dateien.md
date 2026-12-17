---
title: Fichiers partagés
chapter: 05-dateisysteme
lesson: 05-06-geteilte-dateien
order: 6
machine_translated: true
---
L'utilisation partagée de fichiers par plusieurs utilisateurs ou processus est un aspect important de la fonctionnalité des systèmes de fichiers. Cela est rendu possible par différents mécanismes tels que les *Hard Links* et les *Soft Links*, ainsi que par des systèmes de fichiers virtuels.

### Hard Links et Soft Links

Les liens sont un concept des systèmes de fichiers basés sur Unix qui permet d'accéder à un fichier sous différents noms ou depuis différents emplacements du système de fichiers. Il existe deux types principaux de liens : les Hard Links et les Soft Links (également connus sous le nom de liens symboliques).

Les Hard Links constituent des références directes vers les données physiques d'un fichier. Techniquement parlant, un Hard Link est une entrée de répertoire supplémentaire qui pointe vers le même I-Node que le fichier d'origine. Cela signifie que plusieurs noms de fichiers peuvent en réalité représenter le même fichier. Les Hard Links ont quelques propriétés importantes :

- Ils ne peuvent être créés qu'à l'intérieur du même système de fichiers.
- Le fichier d'origine subsiste tant qu'au moins un Hard Link le référence.
- Les modifications apportées au fichier via un Hard Link sont immédiatement visibles pour tous les autres Hard Links.
- Les Hard Links ne peuvent pas référencer de répertoires.

Les Soft Links, en revanche, sont des fichiers autonomes qui ne contiennent que le chemin vers un autre fichier ou un répertoire. Ils ressemblent, par leur mode de fonctionnement, aux raccourcis dans les systèmes Windows. Les Soft Links offrent plus de flexibilité :

- Ils peuvent être créés au-delà des frontières de systèmes de fichiers.
- Ils peuvent référencer des répertoires.
- Si le fichier cible est supprimé, le Soft Link devient invalide (« dangling link »).

La création de liens s'effectue dans les systèmes Unix via la commande `ln`. Un Hard Link est créé avec `ln datei1 linkdateiname1`, tandis qu'un Soft Link est produit avec `ln -s datei1 linkdateiname1`.

L'utilisation de liens présente plusieurs avantages :

- Une utilisation efficace de la mémoire, car plusieurs références vers les mêmes données sont possibles.
- De la flexibilité dans l'organisation des fichiers et des répertoires.
- La possibilité de rendre des fichiers disponibles à plusieurs endroits du système de fichiers, sans les dupliquer.

:::quiz{src="05-06-geteilte-dateien.quiz.json"}:::
