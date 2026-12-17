---
title: Thread Management and Scheduling
machine_translated: true
chapter: 02-prozesse
lesson: 02-06-threadverwaltung-und-scheduling
order: 6
---
### Thread Management and Scheduling

The management and scheduling of threads can be done on two fundamental levels: at the operating system level (kernel-level threads) or at the application level (user-level threads). With kernel-level threads, the operating system takes over the complete management. This is the normal case for modern operating systems. This enables the operating system to schedule and manage threads directly, which is useful when a thread is blocked, since another thread of the same process can then use the CPU immediately.

User-level threads, in contrast, are managed by the application process itself, without the kernel knowing about it. This can be useful in systems that do not offer native thread support, but has the disadvantage that a blocking thread can block the entire process.

The scheduling of threads follows similar principles as process scheduling, with algorithms such as round-robin or priority-based scheduling. In multiprocessor systems, special techniques such as *gang* scheduling are used, in which threads belonging together are executed simultaneously as a group on different CPUs. This prevents processes with many threads from receiving more resources than processes with only one thread.

### Problems with Multithreading

*[work in progress]*

### Threads in Java

The programming language Java offers built-in support for threads. The main concepts of thread programming in Java include:

- The `Thread` class and the `Runnable` interface
- Methods for thread creation, control, and synchronization
- The `synchronized` keyword for thread safety

There are further multithreading concepts (e. g. thread pools) and synchronization mechanisms in Java, which we leave out at this point.

A Java thread can be created by extending the `Thread` class or by implementing the `Runnable` interface. The `run()` method defines the code that is executed in the thread. Threads are started with the `start()` method, which internally calls the `run()` method. Typically, Java threads are mapped onto operating system threads, but this is not mandatory. It is conceivable (and JVMs for embedded systems do this as well) to implement Java threads as user-level threads ("green" threads).

### POSIX Threads

POSIX threads, often referred to as `pthreads`, are a standardized C programming interface for the creation and management of threads in C/C++ and thus compatible programming languages. They offer a cross-platform API for thread programming in Unix-like operating systems. Important functions of the pthreads API include:

- `pthread_create()` for creating new threads
- `pthread_join()` for waiting for a thread to terminate
- `pthread_mutex_lock()` and `pthread_mutex_unlock()` for thread synchronization