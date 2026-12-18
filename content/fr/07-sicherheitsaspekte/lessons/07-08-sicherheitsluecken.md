---
title: Exploitation des vulnérabilités
chapter: 07-sicherheitsaspekte
lesson: 07-08-sicherheitsluecken
order: 8
machine_translated: true
---
L'exploitation de vulnérabilités dans les systèmes d'exploitation et les applications constitue une menace sérieuse pour l'intégrité et la sécurité des systèmes informatiques. Dans cette section, différentes techniques d'exploitation de failles ainsi que des contre-mesures implémentées dans les systèmes d'exploitation modernes sont discutées.

### Attaques par débordement de tampon

Les attaques par débordement de tampon font partie des techniques classiques pour exploiter des vulnérabilités dans les systèmes logiciels. Avec ce type d'attaque, plus de données sont écrites dans un tampon que celui-ci ne peut en contenir, ce qui entraîne l'écrasement de zones mémoire adjacentes. Cela peut conduire à ce que l'assaillant manipule le flux de contrôle du programme et mette son propre code à exécution.

Un exemple typique de débordement de tampon est l'utilisation de fonctions non sûres comme `strcpy` en C, qui n'effectuent aucune vérification de la taille du tampon. En écrasant de manière ciblée le pointeur de retour sur la pile, un assaillant peut rediriger l'exécution du programme vers une adresse quelconque, typiquement vers du code malveillant introduit.

### Protection contre l'exécution de données et Return-to-libc

En réaction aux attaques par débordement de tampon, la protection contre l'exécution de données (Data Execution Prevention, DEP) a été introduite. Les CPU modernes soutiennent cela grâce au bit NX (No-eXecute), qui empêche l'exécution de données dans des segments non-code. Cela rend plus difficile pour les assaillants d'exécuter directement du code introduit.

Comme réponse à cette mesure de protection, les assaillants ont développé la technique du « Return-to-libc ». Au lieu d'introduire son propre code, le retour est manipulé de manière à pointer vers une fonction de bibliothèque déjà présente dans la mémoire. Une cible fréquente est la fonction `system()` dans la bibliothèque standard C, qui permet d'exécuter des commandes shell quelconques.

### Attaques de réutilisation de code

Les attaques de réutilisation de code, comme le Return-Oriented Programming (ROP), représentent une évolution de l'approche Return-to-libc. Avec cette technique, l'assaillant cherche de courtes séquences de code (les soi-disant *gadgets*) dans le code programme existant, qui se terminent par une instruction de retour. Par un enchaînement habile de ces gadgets, un comportement complexe peut être produit, sans introduire de code propre.

Ce type d'attaque est particulièrement efficace contre les systèmes avec protection contre l'exécution de données activée, car seul du code exécutable déjà présent est utilisé.

### Address Space Layout Randomization (ASLR)

Pour rendre les attaques de réutilisation de code plus difficiles, l'Address Space Layout Randomization (ASLR) a été introduite. L'ASLR randomise les adresses mémoire des segments de programme et des bibliothèques à chaque démarrage de programme. Cela rend plus difficile pour les assaillants de prédire les adresses exactes de fonctions ou de gadgets.

Alors que l'ASLR améliore considérablement la sécurité, elle n'est pas infranchissable. Les assaillants ont développé des techniques pour contourner l'ASLR, par exemple en exploitant des fuites de mémoire ou par des attaques répétées qui s'appuient sur des probabilités statistiques.

### Attaques sans modification du flux de contrôle

Toutes les attaques ne visent pas à modifier le flux de contrôle d'un programme. Certaines attaques manipulent à la place des valeurs de données, pour influencer le comportement du programme ou extraire des informations sensibles. Ce type d'attaques, souvent désigné sous le nom de « Data-Only Attacks », est particulièrement difficile à détecter et à empêcher, car elles ne provoquent aucune anomalie apparente dans le déroulement du programme.

:::quiz{src="07-08-sicherheitsluecken.quiz.json"}:::
