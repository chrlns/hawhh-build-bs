---
title: Memoria compartida
chapter: 03-synchronisation
lesson: 03-15-shared-memory
order: 15
machine_translated: true
---
### Memoria compartida

La memoria compartida (shared memory) es un mecanismo eficiente de comunicación entre procesos en los sistemas UNIX, que permite a varios procesos acceder a un área de memoria común. Esto posibilita una transferencia rápida de datos entre procesos, ya que no se requieren operaciones de copia.

El uso de memoria compartida en UNIX se realiza típicamente en tres pasos:

1. Crear o buscar una región de memoria compartida:

    ```
    shmid = shmget(key, size, flag)
    ```

2. Vincularla al espacio de direcciones de un proceso («Shared Memory Attach»):

    ```
    virt_addr = shmat(shmid, &addr, flag)
    ```

3. Acceder al área de memoria compartida mediante operaciones de memoria normales

Al usar memoria compartida es importante tener en cuenta que la sincronización del acceso al área de memoria común es responsabilidad del programador. Para ello deben utilizarse mecanismos de sincronización adicionales como semáforos o mutexes, con el fin de evitar race conditions o corrupción de datos.

### Colas de mensajes

Las colas de mensajes (message queues) ofrecen en los sistemas UNIX un enfoque estructurado para la comunicación asíncrona entre procesos. Permiten a los procesos depositar mensajes en una cola y recibirlos de ella.

El uso de colas de mensajes en UNIX se realiza típicamente en los siguientes pasos:

1. Crear o acceder a una cola de mensajes:

    ```
    msgqid = msgget(key, flag)
    ```

2. Enviar un mensaje:

    ```
    msgsnd(msgqid, &msg, length, flag)
    ```

3. Recibir un mensaje:

    ```
    msgrcv(msgqid, &msg, maxlength, type, flag)
    ```

En la operación `msgrcv` el receptor puede buscar mensajes de un tipo concreto. Si no se encuentra ningún mensaje adecuado, el receptor puede bloquearse o recibir un mensaje de error, según la bandera (flag) configurada.

Las colas de mensajes ofrecen una forma flexible de comunicación entre procesos, en particular cuando se requiere una comunicación asíncrona y tipificada. Existen otros sistemas de bus que se encuentran más bien en un nivel superior de aplicación, p. ej. *dbus*.

### Sockets

Los sockets constituyen en los sistemas UNIX una interfaz versátil para la comunicación en red. Permiten tanto la comunicación local como la comunicación entre procesos a través de la red.

El uso de sockets sigue típicamente el modelo cliente-servidor:

- El servidor crea un socket, lo vincula a una dirección y a un número de puerto concreto y espera conexiones entrantes.
- Los clientes crean un socket y se conectan a la dirección (más el puerto) del servidor.
- Tras una conexión exitosa, ambas partes pueden enviar y recibir datos.

En Java, la programación con sockets está respaldada por las clases del paquete `java.net`.

Los sockets ofrecen una forma flexible y potente de comunicación entre procesos, especialmente para sistemas distribuidos y aplicaciones de red. Son un componente fundamental de los sistemas operativos modernos y constituyen la base de muchos protocolos y servicios de red de niveles superiores.

:::quiz{src="03-15-shared-memory.quiz.json"}:::