---
title: Shared Memory
chapter: 03-synchronisation
lesson: 03-15-shared-memory
order: 15
machine_translated: true
---
### Shared Memory

O shared memory é um mecanismo eficiente de comunicação entre processos em sistemas UNIX, que permite a vários processos acessar uma área de memória compartilhada. Isso permite uma transferência rápida de dados entre processos, pois não são necessárias operações de cópia.

O uso de shared memory em UNIX é feito tipicamente em três etapas:

1. Criar ou buscar uma região de shared memory:

    ```
    shmid = shmget(key, size, flag)
    ```

2. Incorporar ao espaço de endereçamento de um processo («shared memory attach»):

    ```
    virt_addr = shmat(shmid, &addr, flag)
    ```

3. Acessar a área de memória compartilhada por meio de operações normais de memória

Ao usar shared memory, é importante observar que a sincronização do acesso à área de memória compartilhada é responsabilidade do programador. Para isso, é necessário usar mecanismos de sincronização adicionais, como semáforos ou mutexes, a fim de evitar race conditions ou corrupção de dados.

### Filas de mensagens (Message Queues)

As filas de mensagens (message queues) oferecem em sistemas UNIX uma abordagem estruturada para a comunicação assíncrona entre processos. Elas permitem que os processos depositem mensagens em uma fila e as recebam dela.

O uso de filas de mensagens em UNIX é feito tipicamente nas seguintes etapas:

1. Criar ou acessar uma fila de mensagens:

    ```
    msgqid = msgget(key, flag)
    ```

2. Enviar uma mensagem:

    ```
    msgsnd(msgqid, &msg, length, flag)
    ```

3. Receber uma mensagem:

    ```
    msgrcv(msgqid, &msg, maxlength, type, flag)
    ```

Na operação `msgrcv`, o destinatário pode buscar mensagens de um tipo específico. Se nenhuma mensagem correspondente for encontrada, o destinatário pode, conforme o ajuste do indicador (flag), bloquear ou receber uma mensagem de erro.

As filas de mensagens oferecem uma forma flexível de comunicação entre processos, especialmente quando é necessária uma comunicação assíncrona e tipificada. Existem ainda outros sistemas de barramento encontrados em um nível de aplicação mais alto, por exemplo, o *dbus*.

### Sockets

Os sockets representam em sistemas UNIX uma interface versátil para a comunicação em rede. Eles permitem tanto a comunicação local quanto a comunicação em rede entre processos.

O uso de sockets segue tipicamente o modelo cliente-servidor:

- O servidor cria um socket, o vincula a um endereço e a um número de porta específico e aguarda conexões recebidas.
- Os clientes criam um socket e se conectam ao endereço (mais a porta) do servidor.
- Após a conexão bem-sucedida, ambos os lados podem enviar e receber dados.

Em Java, a programação de sockets é suportada pelas classes do pacote `java.net`.

Os sockets oferecem uma forma flexível e poderosa de comunicação entre processos, especialmente para sistemas distribuídos e aplicações de rede. Eles são um componente fundamental dos sistemas operacionais modernos e formam a base para muitos protocolos de rede e serviços de níveis mais altos.

:::quiz{src="03-15-shared-memory.quiz.json"}:::