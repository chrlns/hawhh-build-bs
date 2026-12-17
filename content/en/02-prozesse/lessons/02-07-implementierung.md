---
title: Implementation of Processes and Threads
machine_translated: true
chapter: 02-prozesse
lesson: 02-07-implementierung
order: 7
---
### Implementation in Unix/Linux

In Unix/Linux systems, the implementation of processes and threads is based on a uniform concept that is referred to as a "task". Every task, whether a process or a thread, is identified by a unique task ID. This architecture enables the kernel to treat processes and threads largely in the same way, which is certainly efficient.

Process creation in Unix/Linux traditionally takes place through the `fork()` system call. This call creates an exact copy of the calling process, whereby the new process is referred to as the child process. The `fork()` call returns twice: once in the parent process and once in the newly created child process. To execute different code in the parent process and the child process, the return value of `fork()` is checked: if it is 0, we are in the child process.

For the implementation of threads, Linux offers a special variant of the `fork()` call: `clone()`[^fn1]. The `clone()` system call offers the possibility to precisely specify the portion of the shared process context and address space via parameters. This enables fine-grained control over which resources should be shared between the parent process and the newly created task.

The first implementations of fork were inefficient, because the memory of the parent process was actually copied. This is no longer done today, since, thanks to virtual memory, it is possible to share the memory with the parent process until a write access occurs (copy on write). If a fork is followed by an exec system call, this unnecessary copying is omitted. In the meantime, there is also a system call posix_spawn in the POSIX API, which simplifies the creation of a completely new process.

### Implementation in Windows

In contrast to Unix/Linux, Windows follows a different approach to the implementation of processes and threads. Windows offers complete and native support for threads, which are viewed as the fundamental units of execution. Processes in Windows serve primarily as containers for resources, while threads represent the actual executable units.

Process creation in Windows takes place through the system call `CreateProcess()`. This call is more extensive than the Unix `fork()` and combines the functionalities of `fork()` and `exec()` in a single call. `CreateProcess()` creates a new process and at the same time loads the program code into the address space of the new process. The call returns a "handle" to the new process, which serves as an object reference for further operations.

Threads in Windows are created through the API call `CreateThread()`. Every thread in Windows is a kernel-level thread, which means that the scheduling is carried out directly by the operating system kernel. Windows offers a number of API functions for thread management, including `GetCurrentThread()`, `SuspendThread()`, `ResumeThread()`, `Sleep()`, and `CloseHandle()`.

An important difference from Unix/Linux is that Windows does not maintain an automatic parent-child relationship between processes after creation. Instead, Windows offers the possibility to group processes through so-called job objects (system call `CreateJobObject()`), which enables the joint management of processes.

[^fn1]: https://man7.org/linux/man-pages/man2/clone.2.html

:::quiz{src="02-07-implementierung.quiz.json"}:::