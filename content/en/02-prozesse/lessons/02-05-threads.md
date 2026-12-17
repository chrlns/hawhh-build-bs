---
title: Threads
machine_translated: true
chapter: 02-prozesse
lesson: 02-05-threads
order: 5
---
Threads, also referred to as "lightweight processes", represent a further abstraction in modern operating systems. A thread can be defined as an independent subprocess that runs within a normal process (program). In contrast to full processes, all threads of a process share the same address space, which enables them to access shared variables and resources. Each thread has its own program counter, stack, as well as state information, which is what is meant by its own "thread of execution" (hence the term *thread*).

### Differences Between Processes and Threads

Threads offer some advantages over processes:

- Simplified programming of parallel actions within an application program: in many programming languages it is easier to start new threads within the process and to work with them (e. g. the class `Thread` in Java).
- Efficient cooperation via the shared memory of the process: since all threads share the address space of the parent process, variables can, for example, be used jointly. Even though synchronization structures have to be used here, this type of cooperation is more efficient for many problem domains than at the process level (e. g. via pipes).
- Accelerated execution of parallel actions through faster thread creation and termination compared to processes: since fewer memory areas (only the stack) have to be reserved when creating threads, the creation of threads is often faster than that of new processes.
- Faster switching between threads of a process than between different processes: the context switch between threads of a process is accomplished somewhat faster, since in the processor essentially only the program counter, the stack pointer, and the other registers have to be switched.

Although threads and processes both represent units of execution, there are still these aspects to note:

- Resource usage: A process is a container for resources and can contain multiple threads. Threads within a process share these resources, including the address space, open files, and system resources.
- Isolation: Processes provide stronger isolation, since an error in a process usually does not directly affect other processes. With threads, an error in one thread can impair the entire process.

A helpful analogy to illustrate the relationship between processes and threads is the comparison with a house (process) and its inhabitants (threads). The house provides the facilities (resources) for its inhabitants, while the inhabitants share them and act within the house.

:::quiz{src="02-05-threads.quiz.json"}:::