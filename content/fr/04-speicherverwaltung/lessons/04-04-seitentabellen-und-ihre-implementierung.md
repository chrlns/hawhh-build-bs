---
title: Tables de pages et leur implémentation
chapter: 04-speicherverwaltung
lesson: 04-04-seitentabellen-und-ihre-implementierung
order: 4
machine_translated: true
---
#### Tables de pages et leur implémentation

Les tables de pages sont des structures de données centrales du système de pagination. Elles stockent l'association des numéros de pages virtuels aux numéros de trames de pages physiques. Chaque processus possède sa *propre* table de pages, gérée par le système d'exploitation. Une entrée dans la table de pages contient typiquement :

- Numéro de trame de page
- Bit de validité (valid bit) : indique si la page se trouve en mémoire principale
- Droits d'accès (read, write, execute)
- Bit de référence : est activé lorsqu'on accède à la page
- Bit de modification (dirty bit) : indique si la page a été modifiée

L'implémentation des tables de pages n'est pas tout à fait simple, car elles peuvent devenir très volumineuses avec de grands espaces d'adresses. Différentes techniques sont employées pour traiter ce problème :

- Tables de pages multi-niveaux
- Tables de pages inversées
- Techniques de hachage

#### Tables de pages multi-niveaux

Les tables de pages multi-niveaux sont une solution au problème des grandes tables de pages pour les vastes espaces d'adresses virtuels. Au lieu d'une seule grande table, plusieurs tables plus petites sont utilisées, organisées hiérarchiquement.

Par exemple, dans un système à deux niveaux :

- L'adresse virtuelle est divisée en trois parties : index externe, index interne et offset.
- L'index externe désigne une entrée dans la table de pages de premier niveau.
- Cette entrée pointe vers une table de pages de second niveau.
- L'index interne sélectionne une entrée dans cette table, qui désigne la trame de page réelle.

Cette approche économise de l'espace mémoire, car toutes les tables de second niveau n'ont pas besoin d'être constamment maintenues en mémoire. Elle augmente toutefois la complexité et potentiellement le temps de conversion d'adresses.

#### Tables de pages inversées

Les tables de pages inversées offrent une approche alternative de la gestion des associations de pages, en particulier pour de très grands espaces d'adresses virtuels. Contrairement aux tables de pages conventionnelles, qui ont une entrée pour chaque page virtuelle, une table de pages inversée contient une entrée pour chaque trame de page physique.

Chaque entrée d'une table de pages inversée stocke :

- Le numéro de page virtuel
- L'identifiant (ID) du processus propriétaire
- Des informations de gestion supplémentaires

L'avantage de cette approche est que la taille de la table est proportionnelle à la mémoire physique et non à l'espace d'adresses virtuel. La difficulté réside toutefois dans la recherche de la bonne entrée, car la table ne peut plus être indexée directement via l'adresse virtuelle. Typiquement, des techniques de hachage sont utilisées pour améliorer l'efficacité de la recherche.

:::quiz{src="04-04-seitentabellen-und-ihre-implementierung.quiz.json"}:::
