---
title: Shared Memory
chapter: 03-synchronisation
lesson: 03-15-shared-memory
order: 15
machine_translated: true
---
### Shared Memory

Shared memory is an efficient mechanism for interprocess communication in UNIX systems that allows multiple processes to access a common memory region. This allows fast data transfer between processes, since no copy operations are required.

The use of shared memory in UNIX typically takes place in three steps:

1. Creating or looking up a shared memory region:

    ```
    shmid = shmget(key, size, flag)
    ```

2. Attaching it to a process's address space ("Shared Memory Attach"):

    ```
    virt_addr = shmat(shmid, &addr, flag)
    ```

3. Accessing the common memory region through normal memory operations

When using shared memory, it is important to note that synchronizing access to the common memory region is the responsibility of the programmer. Additional synchronization mechanisms such as semaphores or mutexes must be used for this purpose in order to avoid race conditions or data corruption.

### Message Queues

Message queues offer a structured approach to asynchronous interprocess communication in UNIX systems. They allow processes to store messages in a queue and receive them from it.

The use of message queues in UNIX typically takes place in the following steps:

1. Creating or accessing a message queue:

    ```
    msgqid = msgget(key, flag)
    ```

2. Sending a message:

    ```
    msgsnd(msgqid, &msg, length, flag)
    ```

3. Receiving a message:

    ```
    msgrcv(msgqid, &msg, maxlength, type, flag)
    ```

With the `msgrcv` operation, the receiver can search for messages of a specific type. If no matching message is found, the receiver can block or receive an error message, depending on the flag set.

Message queues offer a flexible way of interprocess communication, especially when asynchronous, typed communication is required. There are also other bus systems that are rather found at the higher application level, e.g. *dbus*.

### Sockets

Sockets represent a versatile interface for network communication in UNIX systems. They enable both local and network-wide communication between processes.

The use of sockets typically follows the client-server model:

- The server creates a socket, binds it to an address and a specific port number, and waits for incoming connections.
- Clients create a socket and connect to the address (plus port) of the server.
- After a successful connection, both sides can send and receive data.

In Java, socket programming is supported by the classes in the `java.net` package.

Sockets offer a flexible and powerful way of interprocess communication, especially for distributed systems and network applications. They are a fundamental component of modern operating systems and form the basis for many higher-level network protocols and services.

:::quiz{src="03-15-shared-memory.quiz.json"}:::