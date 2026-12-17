---
title: Mémoire virtuelle
chapter: 04-speicherverwaltung
lesson: 04-03-virtueller-speicher
order: 3
machine_translated: true
---
La mémoire virtuelle est un concept important des systèmes d'exploitation modernes, qui offre une abstraction de la mémoire principale physique. Elle permet d'exécuter des programmes plus grands que la mémoire principale physique disponible, en découplant l'espace d'adresses d'un processus de la mémoire physique. Le principe de base consiste à ne maintenir en mémoire principale que les parties actuellement nécessaires d'un programme et à stocker le reste sur un support de stockage secondaire, typiquement un SSD/disque dur.

Les principaux avantages de la mémoire virtuelle sont :

- Espaces d'adresses plus grands : les programmes peuvent utiliser un espace d'adresses plus grand que ce qui est physiquement disponible.
- Programmation simplifiée : les développeurs n'ont pas à se soucier de la mémoire physique limitée.
- Multitâche amélioré : davantage de processus peuvent être maintenus en mémoire simultanément.
- Protection : chaque processus reçoit son propre espace d'adresses virtuel, ce qui améliore l'isolation et donc la sécurité.

L'implémentation de la mémoire virtuelle repose sur la division de la mémoire en petites unités qui peuvent être échangées entre la mémoire principale et la mémoire secondaire. Les deux approches principales sont la pagination et la segmentation, la pagination dominant dans les systèmes modernes en raison de sa flexibilité et de son efficacité.

### Pagination

La pagination est une méthode de gestion de la mémoire dans laquelle la mémoire virtuelle et la mémoire physique sont divisées en blocs de taille égale. Ces blocs sont appelés « pages » dans la mémoire virtuelle et « trames de pages » (page frames) dans la mémoire physique. Les tailles de pages typiques sont de 4 KiB, 8 KiB ou 16 KiB, les systèmes modernes pouvant également supporter des pages plus grandes.

Le système de pagination gère l'association des pages virtuelles aux trames de pages physiques. Lorsqu'un processus accède à une adresse virtuelle qui ne se trouve pas en mémoire principale, une faute de page (page fault) se produit. Le système d'exploitation charge alors la page nécessaire depuis le disque dur en mémoire principale, potentiellement en y évacuant une autre page.

#### Mappage des adresses virtuelles sur les adresses réelles

Le mappage des adresses virtuelles sur les adresses physiques est un aspect essentiel du système de pagination. Une adresse virtuelle se compose de deux parties :

- Numéro de page : identifie la page virtuelle
- Offset : position à l'intérieur de la page

La conversion s'effectue en plusieurs étapes :

1. Extraction du numéro de page à partir de l'adresse virtuelle
2. Recherche du numéro de trame de page correspondant dans la table de pages
3. Combinaison du numéro de trame de page avec l'offset pour former l'adresse physique

:::image{src="../media/paging-adressuebersetzung.svg" alt="Schéma de la conversion d'adresses en pagination : adresse virtuelle en numéro de page et offset, recherche dans la table de pages, combinaison en adresse physique" caption="Conversion d'adresses en pagination : le numéro de page passe par la table de pages, l'offset est repris inchangé"}:::

*[en cours]*
