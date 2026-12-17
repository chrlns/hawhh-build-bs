---
title: Bases
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
machine_translated: true
---
## Aperçu

Les systèmes de fichiers constituent l'interface entre la conception abstraite des données dans les programmes d'application et le stockage physique sur supports de données. Ils permettent une organisation, un stockage et un accès efficaces aux données, tout en masquant aux utilisateurs et aux applications la complexité des structures matérielles sous-jacentes.

Dans ce chapitre, nous examinerons en détail les concepts fondamentaux et les techniques d'implémentation des systèmes de fichiers. Nous commencerons par l'examination des éléments de base - fichiers et répertoires - et des opérations qui peuvent être effectuées sur eux. Ensuite, nous nous consacrerons aux différentes méthodes d'organisation des données sur supports de stockage, y compris les concepts d'allocation contiguë, de listes chaînées et de structures indexées telles que les I-Nodes.

Un accent particulier sera mis sur l'implémentation de systèmes de fichiers (simples), sur lesquelles nous étudierons les principes fondamentaux et les propriétés, par exemple la structure typique des systèmes de fichiers, l'importance de la taille de bloc et le rôle du Master Boot Record et des partitions.

Pour illustrer les concepts théoriques, nous examinerons en détail deux exemples concrets de systèmes de fichiers : le système de fichiers UNIX-V7, historiquement important, et le système de fichiers Linux ext2, un peu plus moderne (mais qui est désormais lui aussi ancien). Ces exemples nous aideront à comprendre la mise en pratique des principes discutés.

Enfin, nous nous pencherons sur la question de la fiabilité des systèmes de fichiers. Nous étudierons des méthodes de vérification et de restauration de la cohérence, en particulier l'outil fsck, et nous discuterons de la manière dont les systèmes de fichiers gèrent les incohérences potentielles pouvant résulter de plantages système ou de défaillances matérielles.

### Fichiers et répertoires

Les systèmes de fichiers forment la base du stockage persistant des données dans les systèmes d'exploitation modernes. Ils organisent les informations sous forme de fichiers, qui peuvent être considérés comme des unités logiques de données. Les fichiers servent à la fois de source de données pour les applications et de mémoire à long terme pour les données applicatives. Pour permettre une gestion efficace, les fichiers sont organisés dans des répertoires qui forment une structure hiérarchique.

Un répertoire, également appelé « dossier », remplit plusieurs fonctions importantes. Il établit une correspondance entre les noms de fichiers et les fichiers correspondants et contient une liste de tous les noms de fichiers ainsi que des informations de gestion associées. Ces informations comprennent typiquement les attributs taille, date de stockage, état, éventuellement type de fichier, ainsi que les droits de possession et d'accès. Les répertoires eux-mêmes sont également des fichiers spéciaux qui, dans la plupart des systèmes de fichiers, font partie d'une structure arborescente hiérarchique.

La dénomination des fichiers suit généralement un schéma dans lequel un nom de fichier se compose d'un nom et d'une extension, ce qui n'est toutefois pas obligatoire. Pour identifier plus précisément le type de fichier, on utilise fréquemment des MIME types. Les fichiers peuvent être de différents types, la forme la plus fondamentale étant un flux d'octets.

Dans les systèmes d'exploitation UNIX, des fichiers de périphériques spéciaux constituent également une forme répandue de mise à disposition du matériel en mode utilisateur ; par exemple, des supports de données tels que des disques durs sont également accessibles comme *un* fichier. Le chapitre [Input/Output](../../pages/06-eingabeausgabe/06-01-io-hardware.html) traite plus en détail de cet aspect.

:::quiz{src="05-01-grundlagen.quiz.json"}:::
