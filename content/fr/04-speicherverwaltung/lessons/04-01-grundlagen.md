---
title: Bases
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
machine_translated: true
---
## Aperçu

La gestion efficace de la mémoire principale, ressource la plus importante après le processeur, est une tâche majeure d'un système d'exploitation. Dans ce chapitre, nous nous occuperons en détail des concepts et des techniques de la gestion de la mémoire dans les systèmes d'exploitation modernes.

Nous commencerons par les exigences fondamentales de la gestion de la mémoire principale et nous examinerons différentes méthodes de calcul d'adresses. Nous verrons comment les concepts d'adresses logiques et physiques ont évolué et quel rôle joue la Memory Management Unit (MMU) dans la conversion d'adresses.

Un point central du chapitre est le concept de mémoire virtuelle, qui permet d'exécuter des programmes plus grands que la mémoire principale physique disponible. Nous examinerons en détail la méthode de pagination, y compris le fonctionnement des tables de pages et du Translation Lookaside Buffer (TLB).

Nous accorderons une attention particulière aux différentes stratégies de gestion de la mémoire virtuelle, en particulier aux stratégies de remplacement et d'allocation de mémoire. Nous discuterons de la manière dont ces stratégies influent sur les performances du système et comment des phénomènes tels que le thrashing peut être évité.

Enfin, nous jetterons un coup d'œil à l'implémentation pratique de la gestion de la mémoire dans les systèmes d'exploitation courants tels que Unix et Windows.

### Thrashing

Le thrashing est un état dans lequel un système passe la majeure partie de son temps uniquement à échanger et à réinjecter des pages, au lieu d'effectuer un travail utile. Il apparaît lorsque les ensembles de travail (Working Sets) combinés de tous les processus actifs dépassent la mémoire principale physique : les fautes de page (Page Faults) augmentent, le système continue d'échanger vers la mémoire secondaire, les fautes augmentent à nouveau — un cercle vicieux. Les symptômes typiques sont un taux d'échange élevé combiné à une faible utilisation du CPU. Les mesures de contrôle sont le Load Controlling (réduction des processus actifs, p. ex. par suspension) ainsi que les modèles du Working Set et de la Page Fault Frequency, dans lesquels le taux de fautes de pages est observé et l'allocation de mémoire y est ajustée.

### Exigences de la gestion de la mémoire principale

La gestion de la mémoire principale dans les systèmes d'exploitation modernes doit satisfaire différentes exigences centrales. Une tâche essentielle est l'attribution et la libération automatiques de la mémoire principale pour les processus. Cela décharge le programmeur de la gestion manuelle de la mémoire et augmente l'efficacité de l'utilisation de la mémoire. Une autre exigence importante est la relocalisation (relocation) du code de programme dans la mémoire principale. Cela permet une utilisation flexible de la mémoire disponible, mais exige toutefois un calcul dynamique des adresses à l'exécution.

L'encapsulation de chaque processus par des espaces d'adresses séparés est également essentielle pour garantir la protection et le contrôle d'accès. Cela empêche les processus d'accéder de manière non autorisée à la zone de mémoire d'autres processus. Enfin, la gestion de la mémoire principale doit également supporter l'échange automatique de processus. Cela permet de maintenir dans le système davantage de processus simultanément que la mémoire principale physique disponible.

:::quiz{src="04-01-grundlagen.quiz.json"}:::
