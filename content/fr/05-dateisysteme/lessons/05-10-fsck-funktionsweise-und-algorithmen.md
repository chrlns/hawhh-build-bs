---
title: fsck - Mode de fonctionnement et algorithmes
chapter: 05-dateisysteme
lesson: 05-10-fsck-funktionsweise-und-algorithmen
order: 10
machine_translated: true
---
### fsck - Mode de fonctionnement et algorithmes

L'outil Unix « fsck » (File System Consistency Check) est un exemple particulièrement abouti d'outil de vérification de la cohérence. Son mode de fonctionnement peut être subdivisé en plusieurs phases :

1. Vérification du Superblock : tout d'abord, le Superblock est vérifié quant à sa validité et sa cohérence. En cas de défauts graves, fsck peut recourir à une copie de sauvegarde du Superblock.

2. Blocs libres et I-Nodes : fsck crée deux tables séparées - une pour les blocs utilisés sur la base des informations d'I-Node et une pour les blocs libres sur la base de la liste de libres actuelle. Chaque bloc ne devrait apparaître qu'une seule fois dans l'une des deux tables.

3. Structure de répertoires : la hiérarchie de répertoires est parcourue afin de s'assurer que toutes les entrées de répertoire sont valides et référencent des I-Nodes existants.

4. Compteurs de liens : le nombre de hard links pour chaque fichier est vérifié et comparé à la valeur stockée dans l'I-Node.

5. Blocs de données : il est assuré que tous les blocs de données attribués à des fichiers sont marqués comme occupés et n'apparaissent pas dans la liste de libres.

Lors de l'exécution de ces vérifications, différentes incohérences peuvent survenir :

- Blocs manquants : si un bloc n'est marqué ni comme occupé ni comme libre, fsck l'ajoute à la liste de libres ou crée un nouveau fichier dans le répertoire « Lost+Found ».
- Blocs présents en double dans la liste de libres : fsck nettoie la liste de libres en supprimant les doublons.
- Blocs attribués à plusieurs fichiers : dans ce cas, fsck copie le contenu dans un nouveau bloc libre et adapte en conséquence l'un des I-Nodes concernés.

Il est important de noter que fsck et des outils similaires peuvent certes corriger de nombreuses incohérences, mais n'offrent aucune garantie de restauration complète de toutes les données. Dans certains cas, des données peuvent être perdues de manière irrémédiable, en particulier si des structures critiques du système de fichiers ont été endommagées.

Des systèmes de fichiers tels que ext4 ou ZFS implémentent des techniques supplémentaires comme le journaling ou le Copy-on-Write afin de réduire la probabilité d'incohérences et d'accélérer la restauration. Les systèmes de fichiers à journalisation consignent les modifications avant qu'elles ne soient effectivement effectuées, ce qui permet une restauration plus rapide après un plantage système.

:::quiz{src="05-10-fsck-funktionsweise-und-algorithmen.quiz.json"}:::
