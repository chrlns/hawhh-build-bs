---
title: Processus et gestion des processus
chapter: 01-einfuehrung
lesson: 01-08-prozesse-und-prozessmanagement
order: 8
machine_translated: true
---
### Processus et gestion des processus

Les processus sont des unités d'exécution dans un système d'exploitation. Un *processus* est essentiellement un programme exécutable chargé dans la mémoire. Chaque processus possède son propre espace d'adressage et peut démarrer d'autres processus, ce qui conduit à une structure arborescente de processus.

La *gestion des processus* est l'une des tâches principales du système d'exploitation. Elle comprend la création, la planification et la terminaison de processus ainsi que l'attribution de ressources. Les processus peuvent communiquer avec le noyau par le biais d'appels système et interagir entre eux au moyen de différents mécanismes de communication inter-processus (IPC).

Un aspect important de la gestion des processus est l'*ordonnancement (Scheduling)*, où il est décidé quel processus reçoit du temps CPU et quand. Les systèmes d'exploitation modernes utilisent des algorithmes d'ordonnancement complexes pour garantir une utilisation équitable et efficace des ressources CPU.

### Systèmes de fichiers

Les systèmes de fichiers sont un concept central dans les systèmes d'exploitation. Ils organisent et gèrent des données sur des supports de stockage sous forme de fichiers et de répertoires. Dans les systèmes de type Unix, on utilise le concept « tout est un fichier », c.-à-d. que même les composantes matérielles sont représentées comme un fichier (fichier de périphérique) et peuvent dans de nombreux cas aussi être lues et écrites comme tels.

Les systèmes de fichiers utilisent une structure hiérarchique dans laquelle les fichiers sont organisés dans des répertoires. Chaque processus a un répertoire de travail à l'intérieur de l'arborescence de répertoires d'un système de fichiers. Le répertoire de travail peut être modifié par le biais d'appels système. Les systèmes de fichiers offrent des abstractions comme les fichiers et les répertoires, indépendamment du matériel sous-jacent, et implémentent le contrôle d'accès et des mécanismes de sécurité.

Les systèmes d'exploitation modernes prennent souvent en charge plusieurs types de systèmes de fichiers, beaucoup possédant leur système de fichiers standard. Windows utilise par exemple NTFS, Linux souvent ext4 et FreeBSD mise sur le système de fichiers moderne ZFS. De nombreux systèmes de fichiers sont construits internement de manière similaire et utilisent des concepts du même type, p. ex. le journaling, où les accès en écriture sont d'abord inscrits dans une sorte de journal, afin qu'en cas de coupure de courant l'intégrité du système de fichiers puisse être restaurée plus rapidement.

### Appels système

Les appels système (Syscalls) sont l'interface entre les programmes d'application et le système d'exploitation. Ils permettent un accès contrôlé aux ressources système et forment une frontière de sécurité critique entre le mode utilisateur et le mode noyau.

Les appels système typiques comprennent des opérations telles que la lecture et l'écriture de fichiers, la création et la terminaison de processus ainsi que la gestion de la mémoire. POSIX définit une interface standardisée pour les appels système dans les systèmes de type Unix, tandis que Windows fournit l'API Win32 comme interface vers les fonctions système.

:::info{title="Appels système"}
L'implémentation des appels système varie selon l'architecture. Par exemple, sur les CPU x86/amd64, les appels système sont souvent déclenchés par des instructions spéciales comme `int 0x80` ou `syscall`. Ces mécanismes permettent la transition sécurisée du mode utilisateur vers le mode noyau, où la fonction système proprement dite est exécutée.
:::

:::quiz{src="01-08-prozesse-und-prozessmanagement.quiz.json"}:::
