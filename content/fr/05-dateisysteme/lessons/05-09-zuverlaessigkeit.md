---
title: Fiabilité des systèmes de fichiers
chapter: 05-dateisysteme
lesson: 05-09-zuverlaessigkeit
order: 9
machine_translated: true
---
La fiabilité des systèmes de fichiers est un aspect important, car des pertes ou corruptions de données peuvent avoir des conséquences graves pour les utilisateurs et les applications. En particulier, des plantages système ou des coupures de courant inattendus peuvent conduire à des incohérences dans le système de fichiers, si des données en cache n'ont pas encore été écrites sur le support de données. Pour relever ces défis, différents mécanismes de vérification et de restauration de la cohérence ont été développés.

### Vérification et restauration de la cohérence

L'idée fondamentale de la vérification de la cohérence consiste à comparer l'état actuel du système de fichiers à l'état cohérent attendu et, en cas d'écart, d'intervenir de manière corrective. Cela se fait typiquement au moyen d'outils spéciaux adaptés à la structure respective du système de fichiers. En voici des exemples : `scandisk` pour les systèmes de fichiers FAT, `chkdsk` pour NTFS et `fsck` pour les systèmes basés sur Unix.

Ces outils effectuent une série de vérifications afin de détecter et de corriger différents types d'incohérences. Parmi les problèmes les plus fréquents figurent :

- Des blocs perdus, qui ne sont marqués ni comme occupés ni comme libres
- Des blocs alloués en double, incorrectement attribués à plusieurs fichiers
- Des incohérences dans les structures de répertoires
- Des attributs de fichiers ou des métadonnées défectueux

Certains outils vérifient également les blocs de données en calculant des sommes de contrôle et en les comparant aux sommes de contrôle stockées dans les métadonnées. C'est parfaitement pertinent, car les disques des disques durs mécaniques développent, avec le temps, des défauts de surface. Ces défauts empêchent la lecture de blocs individuels du disque dur. Comme les données utiles (c'est-à-dire les blocs de données) représentent une part bien plus grande des données totales que les métadonnées du système de fichiers, il est plus probable que ces erreurs apparaissent d'abord dans les données utiles, qui ne seraient pas détectées lors de la vérification de cohérence décrite ci-dessus.
Les Solid State Disks (SSD) vieillissent eux aussi avec le temps, de sorte que les blocs de données deviennent avec le temps de plus en plus difficiles à lire. Les systèmes de fichiers actuels tels que ZFS ou btrfs stockent donc en principe des sommes de contrôle pour tous les blocs de données, afin que ces erreurs soient au moins détectées (même si elles ne sont pas encore corrigées).

:::quiz{src="05-09-zuverlaessigkeit.quiz.json"}:::
