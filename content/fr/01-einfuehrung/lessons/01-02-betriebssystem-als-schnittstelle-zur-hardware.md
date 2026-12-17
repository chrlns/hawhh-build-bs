---
title: Le système d'exploitation comme interface vers le matériel
chapter: 01-einfuehrung
lesson: 01-02-betriebssystem-als-schnittstelle-zur-hardware
order: 2
machine_translated: true
---
### Le système d'exploitation comme interface vers le matériel

Le système d'exploitation agit comme une couche intermédiaire entre le matériel physique et le logiciel d'application. Il remplit les fonctions suivantes :

- Abstraction des détails complexes du matériel
- Fourniture d'une interface de programmation standardisée (API) pour les applications
- Gestion de l'accès aux ressources matérielles
- Coordination de demandes concurrentes de différentes applications
- Simplification de l'utilisation du matériel pour les programmes d'application
- Fourniture d'une interface uniforme pour différentes composantes matérielles
- Possibilité de porter du logiciel entre différentes plateformes matérielles

Dans la structure d'un système informatique, le système d'exploitation se situe entre le matériel (y compris le BIOS/le micrologiciel) et les programmes d'application. Il forme ainsi une couche intermédiaire essentielle qui cache aux applications et aux utilisateurs la complexité du matériel sous-jacent.

:::image{src="../media/rechner-schichten.svg" alt="Modèle en couches : programmes d'application au-dessus du système d'exploitation au-dessus du matériel, accès uniquement par le biais d'appels système" caption="Le système d'exploitation comme couche intermédiaire entre le matériel et les applications"}:::
Les programmes d'application doivent être en mesure d'utiliser le matériel du système informatique, sinon ils ne pourraient tout simplement pas être exécutés. Afin que ces programmes d'application n'aient pas à être adaptés coûteusement au matériel le plus diversifié possible, le système d'exploitation offre des interfaces standardisées aux programmes d'application.

Un exemple : un éditeur de texte veut charger un fichier et appelle pour cela la fonction système `open` suivie de `read`. Le fichier souhaité est ouvert et son contenu est restitué à l'éditeur de texte.
Sans ces deux fonctions système, un éditeur de texte devrait au minimum faire le suivant : identifier le support de données physique à partir du chemin du fichier (p. ex. un SSD), puis indiquer au contrôleur SSD que le premier bloc du système de fichiers doit être lu, attendre que le bloc ait été chargé, parcourir le bloc après le bloc du répertoire, du sous-répertoire, etc., découvrir quels blocs de données appartiennent au fichier, ordonner au contrôleur SSD de lire ces blocs, etc.
En parallèle, il faudrait veiller à ce que le pointeur de la souris bouge pendant que l'utilisateur impatient attend le chargement du fichier, et bien plus encore.

Vous le voyez : le système d'exploitation épargne aux applications une bonne partie du travail pénible ! Il agit comme une sorte de « machine étendue » (Tanenbaum 1995, p. 5) qui fait apparaître l'ordinateur, pour les applications et les utilisateurs, comme une unité abstraite et plus maniable. Il cache la complexité et l'individualité des interfaces matérielles derrière des interfaces de système d'exploitation simplifiées et unifiées. L'ordinateur devient ainsi une « boîte noire » dont la complexité interne reste largement invisible pour l'utilisateur et les programmes d'application.

Les programmes d'application peuvent donc aussi être portés relativement facilement d'un système d'exploitation à un autre, tant que les interfaces restent (dans une large mesure) identiques. L'API POSIX est une telle interface de système d'exploitation standardisée, utilisée principalement dans les systèmes de type Unix. Elle définit notamment des appels système et des fonctions de shell.

:::quiz{src="01-02-betriebssystem-als-schnittstelle-zur-hardware.quiz.json"}:::
