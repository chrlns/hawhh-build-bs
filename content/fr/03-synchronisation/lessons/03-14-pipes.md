---
title: Pipes
chapter: 03-synchronisation
lesson: 03-14-pipes
order: 14
machine_translated: true
---
### Pipes

Les pipes sont un mécanisme classique d'UNIX pour la communication inter-processus, qui permet un flux de données unidirectionnel entre processus. Ils fonctionnent selon le principe FIFO (First In, First Out) et offrent une méthode simple mais efficace pour l'échange de données.

Les pipes ont une capacité fixe (tampon interne), d'au moins 512 octets (selon la norme POSIX), typiquement un multiple de la taille de page. Linux utilise par défaut 16 pages comme tampon (voir `PIPE_DEF_BUFFERS` dans `include/linux/pipe_fs_i.h`), donc, selon la taille de page, par ex. 64 KiB. La taille peut être interrogée et modifiée avec la fonction `fcntl`.

Ils prennent en charge des opérations bloquantes pour la lecture et l'écriture. UNIX garantit ici l'exclusion mutuelle lors de l'accès aux pipes.

Il existe deux types de pipes dans UNIX :

1. Pipes anonymes : ceux-ci ne peuvent être utilisés qu'entre processus apparentés et sont créés avec l'appel système « pipe ».
2. Pipes nommées (FIFOs) : ceux-ci permettent la communication entre processus non apparentés et sont visibles dans le système de fichiers.

Le fonctionnement des pipes peut se décrire comme suit :

- Un processus écrivant est exécuté immédiatement s'il reste suffisamment de place dans le pipe. Sinon, il est bloqué.
- Un processus lisant est bloqué s'il veut lire plus d'octets que ceux actuellement présents dans le pipe.

Les pipes sont particulièrement utiles pour l'implémentation de pipelines dans les scripts shell et pour des formes simples de communication inter-processus dans les systèmes UNIX.

**Pipes en Java**

En Java, les pipes sont implémentés par les classes `PipedInputStream` et `PipedOutputStream`. Elles offrent un moyen simple de communication unidirectionnelle entre threads au sein d'un même processus.

Exemple d'utilisation de pipes en Java :

```java
PipedOutputStream pout = new PipedOutputStream();
PipedInputStream pin = new PipedInputStream(pout);

// Schreiben in die Pipe
pout.write(data);

// Lesen aus der Pipe
int byteData = pin.read();
```

Les pipes en Java sont bloquants : `write()` bloque lorsque le pipe est plein, et `read()` bloque lorsque le pipe est vide. Cela correspond au comportement d'un tampon borné dans le problème du producteur/consommateur.

Le passage de messages, en particulier sous forme de pipes, offre un moyen flexible et efficace de communication inter-processus, qui peut être utilisé aussi bien dans des systèmes locaux que dans des systèmes répartis.

:::quiz{src="03-14-pipes.quiz.json"}:::
