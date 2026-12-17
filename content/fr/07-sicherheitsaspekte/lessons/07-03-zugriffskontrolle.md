---
title: Contrôle d'accès et gestion des ressources
chapter: 07-sicherheitsaspekte
lesson: 07-03-zugriffskontrolle
order: 3
machine_translated: true
---
Le contrôle effectif de l'accès aux ressources et leur gestion sont des aspects fondamentaux de la sécurité des systèmes d'exploitation. Dans cette section, trois concepts centraux sont traités : les domaines de protection, les listes de contrôle d'accès et les Capabilities. Ces mécanismes forment la base de l'implémentation des politiques de sécurité dans les systèmes d'exploitation modernes.

### Domaines de protection

Les domaines de protection représentent un concept de structuration et de contrôle des droits d'accès dans les systèmes d'exploitation. Un domaine peut être défini comme un ensemble de paires (objet, droits), où chaque paire spécifie un objet spécifique et un sous-ensemble d'opérations qui peuvent être exécutées sur cet objet.

En pratique, on configure souvent un domaine de protection propre pour chaque utilisateur, qui détermine quelles actions cet utilisateur est autorisé à effectuer. Une caractéristique essentielle des domaines de protection est qu'un processus est toujours exécuté à l'intérieur d'un domaine de protection déterminé. Cela permet un contrôle granulaire des droits d'accès au niveau du système.

Un exemple parlant d'implémentation des domaines de protection se trouve dans les systèmes basés sur UNIX (y compris Linux). Ici, un domaine est défini par la combinaison de l'User ID (UID) et de la Group ID (GID). Lors de la connexion, ces IDs sont attribués à l'utilisateur ou au shell de l'utilisateur. Les processus héritent de ces valeurs, qui sont ensuite utilisées pour la vérification des droits d'accès.

L'utilisation de domaines de protection permet aux systèmes d'exploitation de mettre en œuvre le principe des moindres privilèges (Principle of Least Privilege). Ce principe stipule que chaque processus ne devrait être doté que des droits minimaux nécessaires pour accomplir ses tâches. Cela réduit considérablement l'étendue potentielle des dégâts en cas de compromission.

### Listes de contrôle d'accès (Access Control Lists)

Les listes de contrôle d'accès (ACL) représentent un mécanisme flexible pour l'implémentation de contrôles d'accès fins. Avec cette approche, une liste est tenue pour chaque objet à protéger, déterminant quels sujets (processus ou utilisateurs accédant) quels droits ont sur l'objet.

Un avantage essentiel des ACL réside dans leur flexibilité. Elles permettent la définition de droits d'accès très spécifiques, qui peuvent aller au-delà des droits classiques de lecture, d'écriture et d'exécution (RWX). Cela permet une adaptation précise des droits d'accès aux exigences de systèmes et d'applications complexes.

En outre, les ACL soutiennent le concept de contrôle d'accès basé sur les rôles (Role-Based Access Control, RBAC). Ici, les droits d'accès peuvent être attribués non seulement à des utilisateurs individuels, mais aussi à des groupes ou à des rôles. Cela simplifie considérablement la gestion des droits d'accès dans de grandes organisations, car il suffit d'attribuer des rôles aux utilisateurs, au lieu de devoir définir des droits individuels pour chaque utilisateur et chaque objet.

*[en cours]*

Malgré leur flexibilité, les ACL présentent aussi des inconvénients. La gestion des ACL peut devenir complexe avec un grand nombre d'objets et d'utilisateurs. De plus, la vérification des droits d'accès avec des ACL étendues peut entraîner des pertes de performance, car la liste correspondante doit être parcourue pour chaque accès.
