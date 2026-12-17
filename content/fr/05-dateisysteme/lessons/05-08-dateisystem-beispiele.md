---
title: Exemples de systèmes de fichiers
chapter: 05-dateisysteme
lesson: 05-08-dateisystem-beispiele
order: 8
machine_translated: true
---
L'évolution des systèmes de fichiers a conduit, au fil du temps, à différentes implémentations présentant chacune des avantages et inconvénients spécifiques. Deux exemples ayant posé les bases des systèmes de fichiers modernes sont le système de fichiers UNIX-V7 et le système de fichiers Linux ext2.

### Système de fichiers UNIX-V7

Le système de fichiers UNIX-V7, introduit en 1979, a défini des principes fondamentaux qui trouvent encore aujourd'hui application dans de nombreux systèmes de fichiers modernes. Il se caractérise par les principales caractéristiques suivantes :

- Des fichiers orientés octet (flux), gérés via des I-Nodes
- Une structure de partition avec bloc de démarrage, Superblock, table des I-Nodes et domaine de blocs de données
- L'utilisation d'I-Nodes pour le stockage des informations de fichiers

Un concept central du système de fichiers UNIX-V7 est l'utilisation d'I-Nodes. Chaque I-Node contient les attributs d'un fichier ainsi que des pointeurs vers les blocs de données correspondants. Pour les petits fichiers, les premiers m blocs disque (typiquement 10 ou 12) sont référencés directement dans l'I-Node. Pour les fichiers plus volumineux, des blocs indirects sont utilisés, qui référencent d'autres tables de pointeurs et permettent ainsi la gestion de fichiers plus importants.

*[en cours]*

Une propriété remarquable du système de fichiers UNIX-V7 est la possibilité d'intégrer chaque partition (chaque système de fichiers) à n'importe quel emplacement de la hiérarchie de répertoires (« mount »). Cela permet une organisation flexible du système de fichiers global réparti sur plusieurs supports de données physiques.

La recherche d'un fichier, par exemple `/usr/ast/mbox`, s'effectue progressivement en parcourant la structure de répertoires, chaque étape nécessitant un accès à un I-Node et éventuellement plusieurs accès à des blocs de données.

### Système de fichiers Linux ext2

Le Second Extended Filesystem (ext2) a été développé comme successeur de l'Extended Filesystem (ext) pour Linux et a longtemps constitué le système de fichiers standard de nombreuses distributions Linux. Il s'appuie sur les principes du système de fichiers UNIX-V7, mais introduit des améliorations afin d'augmenter l'évolutivité et de prendre en charge des systèmes de fichiers et des fichiers plus volumineux.

Ext2 organise le support de données en groupes de blocs, ce qui facilite la gestion de grands systèmes de fichiers et améliore les performances en stockant des données et métadonnées apparentées plus près les unes des autres.

*[en cours]*

Chaque groupe de blocs contient une copie du Superblock et descripteurs de groupe, suivis du bitmap de blocs, du bitmap d'I-Nodes, de la table des I-Nodes et des blocs de données.

Ext2 étend le concept d'I-Node en introduisant des champs supplémentaires pour des attributs étendus et des listes de contrôle d'accès (ACL). Cela permet un contrôle plus fin des droits d'accès aux fichiers et prend en charge les exigences modernes en matière de sécurité.

Un autre avantage d'ext2 est sa robustesse face aux plantages système. Bien qu'il n'implémente pas de journaling (cela ne sera introduit qu'avec le successeur ext3), il offre des outils tels que `e2fsck` pour la vérification et la réparation du système de fichiers après des pannes système inattendues.

### Zettabyte File System (ZFS)

*[en cours]*
