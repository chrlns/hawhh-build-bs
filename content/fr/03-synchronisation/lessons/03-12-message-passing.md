---
title: Passage de messages
chapter: 03-synchronisation
lesson: 03-12-message-passing
order: 12
machine_translated: true
---
Le passage de messages (Message Passing) est un paradigme de communication dans lequel des processus ou des threads partagent des données en échangeant des messages. Contrairement aux approches par mémoire partagée (qui viendront plus tard), le passage de messages permet une séparation claire des espaces d'adressage et convient particulièrement bien aux systèmes répartis.

Les opérations de base du passage de messages sont :

- `send(destination, &message)` : envoie un message à un destinataire déterminé
- `receive(source, &message)` : reçoit un message d'un expéditeur déterminé

Le passage de messages est avantageux, car la communication se réduit au simple envoi et à la réception de messages et il s'adapte bien à un grand nombre de participants à la communication.

### Comportement de synchronisation

Le comportement de synchronisation lors du passage de messages peut être réparti en quatre catégories :

1. Envoi bloquant : l'expéditeur est bloqué jusqu'à ce que le message ait été confirmé par le destinataire.
2. Envoi non bloquant : l'expéditeur reprend son exécution dès que le message a été envoyé.
3. Réception bloquante : le destinataire est bloqué jusqu'à l'arrivée d'un message.
4. Réception non bloquante : le destinataire vérifie l'arrivée de messages et reprend son exécution, indépendamment du fait qu'un message soit disponible ou non.

Le choix du comportement de synchronisation dépend des exigences spécifiques de l'application et influence les performances et le comportement du système.

### Adressage

Lors de l'adressage dans le passage de messages, on distingue l'adressage direct et l'adressage indirect :

- Adressage direct : l'expéditeur spécifie explicitement le destinataire du message. Cela exige que l'expéditeur connaisse l'identité du destinataire.
- Adressage indirect : les messages sont envoyés à une station intermédiaire (p. ex. une boîte aux lettres ou un port), depuis laquelle ils peuvent être récupérés par le destinataire. Cela permet un découplage de l'expéditeur et du destinataire.

L'adressage indirect peut prendre différentes formes :

- Relation n:m : boîte aux lettres générale avec accès arbitraire
- Relation n:1 : port (un seul destinataire a le droit d'accéder)
- Relation 1:m : communication par diffusion (broadcast)
- Relation 1:1 : pipe (message sous forme de flux d'octets)

Le passage de messages peut être implémenté de manières diverses ; en Java, cela pourrait par exemple être réalisé via des pipes, que nous examinerons plus en détail dans la section suivante.

:::quiz{src="03-12-message-passing.quiz.json"}:::
