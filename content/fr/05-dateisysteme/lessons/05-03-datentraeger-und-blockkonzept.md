---
title: Supports de données et concept de bloc
chapter: 05-dateisysteme
lesson: 05-03-datentraeger-und-blockkonzept
order: 3
machine_translated: true
---
### Supports de données et concept de bloc

Les systèmes de fichiers sont implémentés sur des supports physiques tels que des disques durs, des SSD, des clés USB ou des cartes de stockage. Ces supports de données mettent généralement à disposition un domaine de stockage linéaire, divisé en blocs. Un bloc (parfois aussi appelé secteur) est la plus petite unité adressable et a typiquement une taille de 512 octets ou 4 kilo-octets. L'adressage s'effectue linéairement par numéros de bloc.

Les systèmes de fichiers utilisent souvent également des blocs comme plus petite unité d'organisation, correspondant à un ou à un multiple d'un bloc physique du support de données. Ces blocs sont également appelés blocs *logiques*.
Le choix de la taille logique de bloc est un aspect important lors de l'implémentation d'un système de fichiers. Une taille de bloc trop grande peut entraîner un gaspillage d'espace pour les petits fichiers, tandis qu'une taille de bloc trop petite engendre un effort de gestion élevé, en particulier pour les fichiers volumineux. Les tailles de bloc typiques vont de 1 KiB (UNIX classique) à 64 KiB (MS-DOS/Windows), 4 KiB représentant une taille standard couramment utilisée.

Pour organiser efficacement les fichiers sur les supports de données, les systèmes de fichiers utilisent différentes méthodes d'allocation. Celles-ci comprennent l'allocation contiguë, l'allocation par liste chaînée et l'utilisation de tables d'allocation de fichiers (FAT) ou d'I-Nodes. Ces méthodes permettent au système d'exploitation de refléter la structure logique des fichiers et des répertoires sur la structure physique des blocs du support de données.

L'implémentation d'un système de fichiers comprend également des structures spéciales telles que le Master Boot Record (MBR), les partitions et le Superblock. Le MBR contient des informations importantes concernant le démarrage du système et le partitionnement du support de données. Chaque partition peut héberger son propre système de fichiers, ce qui permet une flexibilité dans l'organisation des données. Le Superblock d'un système de fichiers contient des informations critiques sur sa structure et ses propriétés. Les systèmes de fichiers stockent fréquemment des copies du Superblock à différents endroits du système de fichiers, afin de pouvoir reconstituer le système de fichiers en cas de défauts matériels tels que des défauts de surface de disques durs.

:::quiz{src="05-03-datentraeger-und-blockkonzept.quiz.json"}:::
