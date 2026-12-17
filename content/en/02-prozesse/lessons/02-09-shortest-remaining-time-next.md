---
title: Shortest Remaining Time Next
machine_translated: true
chapter: 02-prozesse
lesson: 02-09-shortest-remaining-time-next
order: 9
---
#### Shortest Remaining Time Next

This is a preemptive variant of the SJF algorithm. Here, the process with the shortest remaining execution time is selected. When a new process arrives, its execution time is compared with the remaining time of the currently running process. If the time of the new process is shorter, the running process is interrupted. This algorithm optimizes the response time for short processes, but can also lead to longer processes starving.

#### Round Robin

Round robin is a widely used algorithm for interactive systems. Each process is assigned a fixed time slice (quantum). When this expires, the process is interrupted and moved to the end of the ready queue. This approach ensures fairness and prevents the monopolization of the CPU by individual processes. The optimal choice of the quantum size is important: time slices that are too short lead to excessive overhead through frequent context switches, while time slices that are too long worsen the response time (interactivity) for short processes.

Round robin is often used in one variant or another, often in combination with priority classes.

:::info{title="Interrupting running processes"}
How does the operating system interrupt a running process?
This is possible with a timer interrupt: the kernel programs the timer to the length of the quantum, and the timer's interrupt handler ensures that the scheduler is called. The scheduler can then select the next process.
It must of course be ensured that the running process cannot disable or change the interrupts. In user mode this is not possible for it.
:::

#### Priority-Based Scheduling

With this approach, each process is assigned a priority. The scheduler always selects the process with the highest priority. Priorities can be static (fixedly assigned) or dynamic (adjusted during runtime), or a combination of both (fixed base priority with a dynamic component). Often, the round-robin method is applied within a priority class. An extension of this concept is multilevel feedback queueing, in which processes can switch between different priority classes based on their behavior.

### Traditional UNIX Scheduling

Traditional UNIX scheduling is based on a multilevel feedback algorithm with round robin within the individual priority classes. The priorities are recalculated regularly (typically once per second), taking into account the CPU consumption, a "nice" value, and a base priority. This system favors interactive processes and allows users to influence the priority of their processes by adjusting the nice value.

### Windows Scheduling

Windows NT also uses a multilevel feedback system with 32 priority classes, which are divided into two categories: "Real-Time" (16-31) and "Variable" (0-15). The system schedules threads instead of processes. In the variable category, the priorities are dynamically adjusted, whereby the priority of a thread rises when it is waiting for an event, and falls when it consumes a whole time slice. Windows additionally offers APIs that allow developers to control the priorities of processes and threads.

:::quiz{src="02-09-shortest-remaining-time-next.quiz.json"}:::