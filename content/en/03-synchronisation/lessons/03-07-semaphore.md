---
title: Semaphores
chapter: 03-synchronisation
lesson: 03-07-semaphore
order: 7
machine_translated: true
---
Semaphores are a concept for process synchronization that was introduced by Edsger W. Dijkstra in 1965. A semaphore is a locking mechanism that blocks processes or releases them again under certain conditions. The basic structure of a semaphore consists of an integer counter variable $S \geq 0$, a queue of processes, and two atomic access operations:

- P(S) ("pass"): Tries to obtain permission to pass. If S == 0, the process is queued in the wait queue; otherwise S is decremented and the process can enter.
- V(S) ("leave"): Signals leaving the critical section, increments S, and wakes up a waiting process if necessary.

The implementation of semaphores is typically done by the operating system, whereby the uninterruptibility of the operations is guaranteed by hardware support (e.g. by the "TestAndSet" instruction).

### Counting Semaphores

Counting semaphores are initialized with a value n > 0 and can be used to manage multiple resources. The operations P(S) and V(S) are defined as follows:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S--;

V(S): S++;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Counting semaphores are particularly well suited for managing buffers and for enforcing ordering conditions, such as in the "producer-consumer" problem.

### Binary Semaphores (Mutex)

A binary semaphore, sometimes also referred to as a mutex (mutual exclusion), is a special case of the counting semaphore in which S can only take the values 0 and 1. It is typically used for mutual exclusion when accessing shared resources. The operations are similar to those of counting semaphores, but S is set directly to 1 during the V operation:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S = 0;

V(S): S = 1;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Mutexes are commonly implemented in programming languages or in threading libraries such as pthreads.

Although a mutex is considered a special case of a semaphore, there is a difference that is decisive in practice in libraries such as pthreads: semaphores can usually be used by any process without restrictions. Every process may call P or V. A mutex may usually only be unlocked by the process that also locked it.

:::quiz{src="03-07-semaphore.quiz.json"}:::