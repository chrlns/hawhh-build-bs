---
title: Mémoire partagée
chapter: 03-synchronisation
lesson: 03-15-shared-memory
order: 15
machine_translated: true
---
### Mémoire partagée

La mémoire partagée (Shared Memory) est un mécanisme efficace de communication inter-processus dans les systèmes UNIX, qui permet à plusieurs processus d'accéder à une zone de mémoire commune. Cela permet une transmission rapide de données entre processus, car aucune opération de copie n'est requise.

L'utilisation de la mémoire partagée dans UNIX se déroule typiquement en trois étapes :

1. Création ou recherche d'une région de mémoire partagée :

    ```
    shmid = shmget(key, size, flag)
    ```

2. Insertion dans l'espace d'adressage d'un processus (« Shared Memory Attach ») :

    ```
    virt_addr = shmat(shmid, &addr, flag)
    ```

3. Accès à la zone de mémoire commune par des opérations mémoire normales

Lors de l'utilisation de la mémoire partagée, il est important de noter que la synchronisation de l'accès à la zone de mémoire commune relève de la responsabilité du programmeur. Pour ce faire, des mécanismes de synchronisation supplémentaires tels que des sémaphores ou des mutex doivent être utilisés, afin d'éviter les race conditions ou la corruption de données.

### Files de messages

Les files de messages (Message Queues) offrent dans les systèmes UNIX une approche structurée pour la communication inter-processus asynchrone. Elles permettent aux processus de déposer des messages dans une file et de les recevoir de celle-ci.

L'utilisation des files de messages dans UNIX se déroule typiquement en les étapes suivantes :

1. Création de ou accès à une file de messages :

    ```
    msgqid = msgget(key, flag)
    ```

2. Envoi d'un message :

    ```
    msgsnd(msgqid, &msg, length, flag)
    ```

3. Réception d'un message :

    ```
    msgrcv(msgqid, &msg, maxlength, type, flag)
    ```

Lors de l'opération `msgrcv`, le destinataire peut rechercher des messages d'un type déterminé. Si aucun message correspondant n'est trouvé, le destinataire peut, selon le drapeau fixé, être bloqué ou recevoir un message d'erreur.

Les files de messages offrent un moyen flexible de communication inter-processus, en particulier lorsqu'une communication asynchrone et typée est requise. Il existe d'autres systèmes de bus qui se trouvent plutôt à un niveau d'application plus élevé, p. ex. *dbus*.

### Sockets

Les sockets représentent dans les systèmes UNIX une interface polyvalente pour la communication réseau. Ils permettent à la fois la communication locale et la communication à l'échelle du réseau entre processus.

L'utilisation des sockets suit typiquement le modèle client-serveur :

- Le serveur crée un socket, le lie à une adresse et à un numéro de port déterminé, et attend les connexions entrantes.
- Les clients créent un socket et se connectent à l'adresse (plus le port) du serveur.
- Après une connexion réussie, les deux parties peuvent envoyer et recevoir des données.

En Java, la programmation de sockets est prise en charge par les classes du paquet `java.net`.

Les sockets offrent un moyen flexible et puissant de communication inter-processus, en particulier pour les systèmes répartis et les applications réseau. Ils constituent un élément fondamental des systèmes d'exploitation modernes et forment la base de nombreux protocoles et services réseau de niveau supérieur.

:::quiz{src="03-15-shared-memory.quiz.json"}:::
