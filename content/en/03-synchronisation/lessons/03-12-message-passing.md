---
title: Message Passing
chapter: 03-synchronisation
lesson: 03-12-message-passing
order: 12
machine_translated: true
---
Message Passing is a communication paradigm in which processes or threads share data by exchanging messages. In contrast to shared-memory approaches (coming later), message passing enables a clear separation of address spaces and is particularly well suited for distributed systems.

The fundamental operations in message passing are:

- `send(destination, &message)`: Sends a message to a specific receiver
- `receive(source, &message)`: Receives a message from a specific sender

Message passing is advantageous because the communication is reduced to the clear sending and receiving of messages and it scales well even with many communication participants.

### Synchronization Behavior

The synchronization behavior in message passing can be divided into four categories:

1. Blocking send: The sender is blocked until the message has been acknowledged by the receiver.
2. Non-blocking send: The sender continues its execution as soon as the message has been sent.
3. Blocking receive: The receiver is blocked until a message arrives.
4. Non-blocking receive: The receiver checks for incoming messages and continues its execution regardless of whether a message is available.

The choice of synchronization behavior depends on the specific requirements of the application and influences the performance and behavior of the system.

### Addressing

When addressing in message passing, one distinguishes between direct and indirect addressing:

- Direct addressing: The sender explicitly specifies the receiver of the message. This requires that the sender knows the identity of the receiver.
- Indirect addressing: Messages are sent to an intermediate station (e.g. a mailbox or a port) from which they can be picked up by the receiver. This enables a decoupling of sender and receiver.

Indirect addressing can take various forms:

- n:m relationship: General mailbox with arbitrary access
- n:1 relationship: Port (only one receiver may access it)
- 1:m relationship: Broadcast communication
- 1:1 relationship: Pipe (message as a byte stream)

Message passing can be implemented in a variety of ways; in Java, for example, this could be realized via pipes, which we will look at in more detail in the following section.

:::quiz{src="03-12-message-passing.quiz.json"}:::