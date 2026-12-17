---
title: Périphériques de sortie
chapter: 06-eingabeausgabe
lesson: 06-06-ausgabegeraete
order: 6
machine_translated: true
---
### Périphériques de sortie

Les périphériques de sortie sont l'interface principale entre l'ordinateur et l'utilisateur. Nous examinons ici à la fois des méthodes de sortie basées sur le texte et des méthodes graphiques.

#### Sortie en mode texte

Le mode texte est une forme fondamentale de sortie, qui est encore utilisée aujourd'hui dans de nombreux systèmes, en particulier pendant le processus de démarrage ou dans les environnements de console. Sur les PC x86, on utilise typiquement le VGA Mode 3, qui offre une résolution de 80x25 caractères.

La mémoire d'écran du mode texte est en règle générale un tampon linéaire qui commence, sur les systèmes x86, à l'adresse 0xB8000. Chaque caractère est représenté par deux octets : un octet pour le code ASCII et un octet pour des attributs tels que les couleurs de premier plan et d'arrière-plan.

#### Interfaces graphiques utilisateur

Les systèmes d'exploitation modernes utilisent principalement des interfaces graphiques utilisateur (GUI). Celles-ci reposent sur le concept du framebuffer, une zone de mémoire linéaire dans laquelle chaque pixel est représenté par ses valeurs de couleur. Le framebuffer est mappé par MMIO dans l'espace d'adresses virtuel et peut être écrit au moyen d'opérations de copie normales.

Un schéma de couleurs typique est RGB, où chaque pixel est représenté par trois octets (pour le rouge, le vert et le bleu). Le framebuffer est copié périodiquement dans la mémoire graphique de la carte graphique afin de mettre à jour l'affichage.

Les systèmes GUI plus complexes, tels que le système X Window, offrent des niveaux d'abstraction supplémentaires qui permettent à plusieurs applications de dessiner simultanément à l'écran sans se influer mutuellement.

#### Cartes graphiques et leur architecture

Les cartes graphiques modernes sont des systèmes hautement complexes qui vont bien au-delà de la simple représentation des pixels. Elles sont responsables de :

- Rendus de graphiques 2D et 3D
- Exécution de calculs SIMD, en particulier pour les shaders dans les applications 3D ou pour l'entraînement et l'inférence de modèles d'IA
- Encodage et décodage vidéo accélérés par le matériel

La programmation des cartes graphiques s'effectue via des API spécialisées telles qu'OpenGL, Vulkan ou DirectX. Ces interfaces abstraient l'architecture matérielle complexe et permettent aux développeurs d'utiliser efficacement la puissance des GPU modernes. Vulkan n'est en revanche qu'une couche d'abstraction très mince et permet (et impose) un accès très fingranulaire au matériel.

L'intégration des cartes graphiques dans le système d'exploitation va bien au-delà du concept traditionnel des Block Devices ou des Character Devices. Les accélérateurs graphiques modernes disposent, en plus de leur mémoire vidéo, de processeurs auxiliaires propres sur lesquels tournent des systèmes d'exploitation spécialement adaptés.

:::quiz{src="06-06-ausgabegeraete.quiz.json"}:::
