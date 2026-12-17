---
title: Monitors
chapter: 03-synchronisation
lesson: 03-10-monitore
order: 10
machine_translated: true
---
Monitors are a synchronization concept that was introduced independently by Per Brinch Hansen (1973) and C.A.R. Hoare (1974). A monitor encapsulates shared data and the operations that access this data in a module. The basic concept of a monitor is that at any point in time only one thread can be active inside the monitor, whereby mutual exclusion is automatically guaranteed.

The main advantages of monitors are:

- Simplification of synchronization programming through encapsulation of the synchronization logic
- Automatic guarantee of mutual exclusion
- Higher level of abstraction compared to lower-level synchronization mechanisms such as semaphores

In addition to synchronized methods, monitors also offer condition variables, which allow threads to wait for certain conditions and to notify other threads when these conditions are fulfilled.

### Monitors in Java

In Java, the monitor concept is integrated directly into the language. Every Java object implicitly possesses a monitor, which can be activated using the keyword "synchronized". Monitors are used in Java in two ways:

1. Synchronized methods: By placing the keyword "synchronized" before a method declaration, the entire method body (together with all other corresponding synchronized methods of the class) becomes a critical section.
2. Synchronized blocks: By using a "synchronized" block within a method, a specific code section can be defined as a critical region.

Example of a synchronized method:

```java
public synchronized void criticalSection() {
    // Kritischer Abschnitt
}
```

Example of a synchronized block:

```java
public void someMethod() {
    synchronized(this) {
        // Kritischer Abschnitt
    }
}
```

In the vast majority of cases, the second variant with synchronized blocks is to be preferred for performance reasons.

### Mutual Exclusion with Monitors

Mutual exclusion is enforced automatically in monitors. When a thread enters a synchronized method or a synchronized block, it acquires the monitor lock of the corresponding object. Other threads that try to enter synchronized methods or blocks of the same object are blocked and queued in the monitor wait queue until the first thread leaves the monitor.

### Ordering Conditions in Monitors

For more complex synchronization scenarios in which threads must wait for certain conditions, monitors in Java offer the methods `wait()`, `notify()`, and `notifyAll()`. These methods allow threads to wait inside a monitor and to notify other threads:

- `wait()`: A thread releases the monitor and waits until it is notified by another thread.
- `notify()`: Wakes up a single waiting thread.
- `notifyAll()`: Wakes up all waiting threads.

These methods must always be called within a synchronized context.

In addition, the `java.util.concurrent` package provides advanced synchronization mechanisms such as `ReentrantLock` and `Condition`, which enable finer control over synchronization.

:::quiz{src="03-10-monitore.quiz.json"}:::