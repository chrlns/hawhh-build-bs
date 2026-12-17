---
title: Opérations sur les fichiers et opérations sur les répertoires
chapter: 05-dateisysteme
lesson: 05-02-dateioperationen-und-verzeichnisoperationen
order: 2
machine_translated: true
---
### Opérations sur les fichiers et opérations sur les répertoires

Les systèmes d'exploitation fournissent un ensemble d'opérations permettant d'interagir avec les fichiers et les répertoires.
Parmi les opérations fondamentales sur les fichiers figurent la création (`create`), la suppression (`remove`), l'ouverture (`open`), la fermeture (`close`), la lecture (`read`), l'écriture (`write`), l'ajout en fin de fichier (`append`) et le positionnement de la position de lecture/écriture (`seek`). En outre, des attributs peuvent être lus et définis, des fichiers renommés et des références symboliques ou directes (liens) créés. Ces opérations sont généralement mises à disposition sous forme d'appels système.

Les systèmes compatibles POSIX proposent des fonctions standardisées telles que `open()`, `close()`, `read()`, `write()` et `fcntl()`. Ces fonctions fonctionnent typiquement de manière synchrone (bloquante), mais peuvent aussi être exécutées de manière asynchrone dans des implémentations étendues.
Une forme particulière d'accès aux fichiers est celle des Memory Mapped Files, dans lesquels les fichiers sont mappés directement dans la mémoire virtuelle, ce qui permet un accès parallèle et aléatoire par plusieurs processus. De plus, de cette manière, on peut ouvrir et traiter des fichiers très volumineux qui, autrement, ne tiendraient pas dans la mémoire vive.

Les opérations sur les répertoires comprennent la création (`mkdir`), la suppression (`rmdir`), l'ouverture (`opendir`), la fermeture (`closedir`) et la lecture (`readdir`) de répertoires. Ces opérations spéciales complètent les opérations générales sur les fichiers, car les répertoires peuvent eux aussi, en fin de compte, être considérés comme des fichiers spéciaux.

:::quiz{src="05-02-dateioperationen-und-verzeichnisoperationen.quiz.json"}:::
