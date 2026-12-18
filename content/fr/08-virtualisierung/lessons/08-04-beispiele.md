---
title: Exemples de solutions de virtualisation
chapter: 08-virtualisierung
lesson: 08-04-beispiele
order: 4
machine_translated: true
---
### Oracle VirtualBox

Oracle VirtualBox est un hyperviseur de type 2 qui offrait à l'origine uniquement la virtualisation x86 avec support de l'hôte, mais qui est disponible depuis la version 7.1 également pour les hôtes MacOS/ARM. VirtualBox offre plusieurs configurations réseau virtuelles (NAT, Bridged, Host-only, Internal) et l'accélération 3D via les Guest Additions pour les invités populaires.

### QEMU

QEMU est un émulateur et un virtualiseur libres avec Binary Translation dynamique. Il prend en charge une grande variété d'architectures, dont ARM (32 bits et 64 bits), Raspberry Pi, MIPS, x86/x86_64 et SPARC. QEMU peut exécuter des systèmes d'exploitation pour différentes architectures et prend en charge le débogage en mode noyau avec EXDI.

### Linux Containers (LXC)

Linux Containers[^fn1] (LXC) est un moyen léger de fournir, sur un système Linux, plusieurs environnements système isolés les uns des autres qui peuvent partager le noyau Linux du système hôte. LXC se compose d'un ensemble d'outils et de bibliothèques et utilise les Kernel Namespaces, AppArmor/SELinux, les chroots ainsi que les cgroups pour fournir des environnements système séparés.

Les conteneurs utilisent certes le noyau du système hôte et peuvent ainsi accéder au matériel de l'hôte, mais ils n'ont pas besoin d'utiliser la même distribution Linux. Il est concevable de faire tourner plusieurs LXC RedHat Linux sur un hôte Debian, à condition que tous coopèrent avec la version du noyau de l'hôte.
LXC fait partie de toutes les distributions Linux courantes et est fourni en règle générale avec un ensemble de modèles permettant de créer des LXC avec différentes distributions Linux.

:::try{title="Créer et démarrer un LXC"}
Si les outils LXC sont installés, il est facile de créer et d'utiliser des LXC.

Création d'un conteneur avec le peu utile nom `test`, où la distribution peut être sélectionnée à partir d'une liste (`-P` peut aussi être omis) :
`# lxc-create -n test -t download -P /pfad/zum/containerlager`

Démarrage du conteneur :
`# lxc-start -n test -P /pfad/zum/containerlager`

Arrêt du conteneur :
`# lxc-stop -n test -P /pfad/zum/containerlager`

Habituellement, aucun mot de passe root n'est attribué au conteneur. Nous pouvons nous connecter, depuis le système hôte, à un shell root du conteneur :
`host# lxc-attach -n test`
`test#`

Si nous voulons savoir quels LXC sont disponibles sur l'hôte et quel est leur statut, nous pouvons utiliser `lxc-ls -f`.
:::

### FreeBSD Jails

Les FreeBSD Jails sont une extension de chroot, un appel système permettant de modifier le répertoire racine d'un processus et de tous ses processus enfants. Cela permet de simuler à un processus son propre système. Les BSD-Unix empêchent un processus de quitter l'environnement chroot, ce qui crée une prison pour les processus.

[^fn1]: [https://linuxcontainers.org](https://linuxcontainers.org)

:::quiz{src="08-04-beispiele.quiz.json"}:::
