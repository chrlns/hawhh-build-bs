---
title: Master Boot Record et partitions
chapter: 05-dateisysteme
lesson: 05-05-master-boot-record-und-partitionen
order: 5
machine_translated: true
---
### Master Boot Record et partitions

Le Master Boot Record (MBR) est un domaine spécial au début d'un support de données, qui contient des informations fondamentales sur le partitionnement et le processus de démarrage. Il se compose typiquement de :

- D'un code de bootloader : du code exécutable avec lequel est lancé soit le noyau, soit (plus fréquemment) des chargeurs de système plus performants tels que GRUB.
- D'une table de partitions
- D'une signature permettant l'identification du MBR

Les partitions permettent la subdivision d'un support de données physique en unités logiques qui peuvent chacune contenir leur propre système de fichiers. Cela permet la coexistence de différents systèmes d'exploitation sur un même support de données et une organisation plus flexible de l'espace de stockage.

:::image{src="../media/plattenlayout.svg" alt="Structure d'un support de données orienté bloc : MBR avec bootloader et table de partitions, suivis des partitions et de domaines libres" caption="Support de données orienté bloc : MBR, table de partitions et partitions"}:::

Le processus de démarrage classique (Legacy Boot) commence avec le BIOS, qui lit le MBR et exécute son code de démarrage. Le code du MBR identifie la partition active, charge son bloc de démarrage et transfère le contrôle au système d'exploitation qui y est stocké. Les systèmes modernes utilisent UEFI : celui-ci démarre habituellement non pas via le MBR, mais via la GUID Partition Table (GPT) et la partition système EFI ; pour des raisons de compatibilité, UEFI peut toutefois aussi démarrer à partir de disques MBR (CSM/« Legacy Support »).

Les systèmes de fichiers plus modernes tels que ext4 ou NTFS s'appuient sur les principes fondamentaux discutés ici et les étendent par des fonctions avancées telles que le journaling, le chiffrement et l'allocation dynamique d'I-Nodes.

:::quiz{src="05-05-master-boot-record-und-partitionen.quiz.json"}:::
