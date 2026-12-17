---
title: Process States and Management
machine_translated: true
chapter: 02-prozesse
lesson: 02-03-prozessverwaltung
order: 3
---
### Pseudo-Parallelism

In modern operating systems, the illusion of parallelism is created by a concept called pseudo-parallelism or multiprogramming. This concept makes it possible to execute several processes apparently simultaneously, even if only a single processor is available. Although today several CPU cores are usually always available, the number of processes is typically significantly larger than the number of CPU cores. Thus, several processes are in main memory at the same time and compete for the available resources, in particular the CPU time. The operating system carries out a regular switch of the active process, whereby at each switch the register contents, that is, the process context, are saved. This operation is referred to as a context switch. The allocation of the CPU to a process is done by a special component of the operating system, the so-called scheduler. Pseudo-parallelism is achieved through the fast switching between the processes, which is usually not perceptible to the user ($< 50$ ms). This improves the perceived system performance at the expense of overall efficiency, since CPU time is required in the scheduler.

### States of Processes

During its lifetime, a process passes through various states.

The fundamental states that a process can assume are:

- Ready: The process is ready to execute and is waiting to be assigned the CPU by the scheduler.
- Running: The process is currently being executed by the CPU.
- Blocked (Waiting): The process is waiting for an event, for example, the completion of an I/O operation.

In addition to these main states, there are also the states "Created" (upon process creation) and "Terminated" (upon process termination). The transition between these states is controlled by the operating system and is based on scheduling decisions and system events. A process in the state "Ready" can be selected by the scheduler and put into the state "Running". A running process can either be put back into the state "Ready" by a time slice expiring (preemption) or transition into the state "Blocked" by means of a blocking operation. As soon as the expected event occurs, a blocked process switches back to the state "Ready".

:::image{src="../media/prozess-zustandsdiagramm.svg" alt="State diagram: New, Ready, Running, Blocked, Terminated with transitions" caption="The state model of a process at a glance"}:::

### Process Creation

The creation of new processes happens constantly in operating systems and for various reasons. The main reasons include system initialization during booting, in which initial processes such as foreground processes for user interactions and background processes (daemons or services) are started. Further occasions are system calls by running processes, user requests through the starting of programs, and the initiation of batch jobs in batch processing systems. The implementation of process creation is usually done through a system call.

:::quiz{src="02-03-prozessverwaltung.quiz.json"}:::