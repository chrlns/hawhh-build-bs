---
title: Translation Lookaside Buffer (TLB)
chapter: 04-speicherverwaltung
lesson: 04-05-translation-lookaside-buffer-tlb
order: 5
machine_translated: true
---
#### Translation Lookaside Buffer (TLB)

Le Translation Lookaside Buffer (TLB) est une cache spéciale de la Memory Management Unit (MMU) qui stocke les traductions récemment utilisées d'adresses virtuelles en adresses physiques. Le TLB accélère considérablement le processus de conversion d'adresses, car il peut fournir les traductions fréquemment utilisées sans accès à la table de pages en mémoire principale.

Le TLB fonctionne selon le principe suivant :

1. Lors d'une conversion d'adresses, on cherche d'abord dans le TLB.
2. En cas de correspondance dans le TLB (hit), l'adresse physique est renvoyée directement.
3. En cas d'échec du TLB (miss), la table de pages est consultée et le TLB est mis à jour.

L'efficacité du TLB repose sur le principe de localité, car les programmes ont tendance à accéder à un nombre relativement restreint de pages sur de courtes périodes.

:::image{src="../media/tlb-ablauf.svg" alt="Diagramme de flux : adresse virtuelle, une correspondance TLB fournit l'adresse physique directement, en cas d'échec la table de pages est consultée et le TLB complété" caption="Conversion TLB en cas de correspondance et d'échec"}:::

### Stratégies de pagination

#### Stratégies de remplacement

Les stratégies de remplacement déterminent quelle page doit être retirée de la mémoire principale lorsqu'il faut de la place pour une nouvelle page. L'objectif est de minimiser le taux de fautes de page. Quelques stratégies importantes sont :

- FIFO (First-In-First-Out) : la plus ancienne page est remplacée. Simple à implémenter, mais souvent non optimale.
- LRU (Least Recently Used) : la page qui n'a pas été utilisée depuis le plus longtemps est remplacée. Théoriquement très efficace, mais coûteuse à implémenter.
- Algorithme de l'horloge (Clock) : une approximation du LRU, plus simple à implémenter. Elle utilise un « bit de référence » pour chaque page et simule une aiguille d'horloge qui parcourt les pages.
- Random : sélection aléatoire de la page à remplacer. Surprenamment efficace en pratique et simple à implémenter.

Le choix de la stratégie de remplacement a une influence considérable sur les performances du système et doit être adapté avec soin aux exigences et aux caractéristiques du système.

#### Stratégies d'allocation de mémoire

Les stratégies d'allocation de mémoire traitent de la question de savoir combien de trames de pages doivent être attribuées à chaque processus. Il s'agit d'un équilibre entre la maximisation de la multiprogrammation et la minimisation du taux de fautes de page. Les approches importantes sont :

- Allocation fixe : à chaque processus est attribuée un nombre fixe de trames de pages. Simple, mais rigide.
- Allocation proportionnelle : l'allocation est basée sur la taille du processus. Plus équitable, mais potentiellement non optimale par rapport aux exigences réelles.
- Modèle du Working Set : repose sur l'idée qu'un processus peut travailler efficacement si son « Working Set » (l'ensemble des pages actuellement nécessaires) se trouve en mémoire principale. L'allocation s'adapte dynamiquement aux besoins du processus.
- Page Fault Frequency (PFF) : ajuste l'allocation en fonction du taux de fautes de page du processus. Si le taux est trop élevé, davantage de trames de pages sont attribuées ; s'il est trop bas, des trames de pages sont retirées.

Ces stratégies visent à trouver un équilibre optimal entre les ressources du système et les exigences des processus, afin de maximiser les performances globales du système.

:::quiz{src="04-05-translation-lookaside-buffer-tlb.quiz.json"}:::
