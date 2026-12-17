---
title: POSIX Synchronization Mechanisms
chapter: 03-synchronisation
lesson: 03-13-posix-synchronisation
order: 13
machine_translated: true
---
### Signals

Signals are a mechanism in UNIX systems for interprocess communication and process control. They make it possible to inform processes about events that have occurred and to react to them. The main characteristics of signals in UNIX are:

- Signals are software interrupts that can be sent to processes asynchronously.
- They can be sent from one process to another or internally by the operating system kernel.
- Processes can define signal handlers in order to react to specific signals.
- The sending and receiving of signals is managed by the operating system kernel.

An important aspect of signals is that signals occurring simultaneously are presented to the process without a predictable order. This can lead to challenges in programming, especially when the order of signal processing is critical.

Signals are frequently used for various purposes, such as:

- Process control (e.g. SIGKILL to terminate a process)
- Error handling (e.g. SIGSEGV for memory access violations)
- Communication between processes
- Time-triggered events (e.g. SIGALRM for timers)

The use of signals requires careful programming, since they can lead to race conditions and other hard-to-debug problems.

:::quiz{src="03-13-posix-synchronisation.quiz.json"}:::