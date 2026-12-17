---
title: Composants techniques de la virtualisation
chapter: 08-virtualisierung
lesson: 08-03-bausteine
order: 3
machine_translated: true
---
### CPU virtuel

Une CPU virtuelle (VCPU) représente un état CPU pour une VM. Le VMM bascule, lors du changement de contexte, du processus de la VM vers un état VCPU. Une VCPU par VM signifie qu'un processus de VM s'exécute sur l'hôte par VM.

### Trap-and-Emulate

Trap-and-Emulate est un mécanisme qui permet à une VM d'exécuter du code en mode noyau pour son système d'exploitation invité. Le processus de VM s'exécute typiquement en mode utilisateur de l'hôte. Lorsque la VM exécute du code privilégié qui exige le mode noyau physique, cela provoque une erreur sur l'hôte qui est interceptée par un trap dans le VMM. Le VMM émule alors la commande privilégiée et met à jour la VCPU.

### Binary Translation

La Binary Translation est une méthode par laquelle le VMM remplace les commandes privilégiées du système invité par des commandes non privilégiées qui modifient l'état VCPU comme souhaité. Le VMM doit pour cela intervenir dans l'exécution de la VCPU. Le caching peut ici améliorer les performances.

### Nested Page Tables (NPT)

Les Nested Page Tables, également connues sous le nom de Second Level Address Translation (SLAT), sont une méthode par laquelle la CPU prend en charge une couche de pagination supplémentaire, transparente pour les systèmes d'exploitation invités. Sans support par la CPU, elles sont désignées comme Shadow Page Tables. Avec support par la CPU, elles sont désignées comme Extended Page Tables (EPT).

:::quiz{src="08-03-bausteine.quiz.json"}:::
