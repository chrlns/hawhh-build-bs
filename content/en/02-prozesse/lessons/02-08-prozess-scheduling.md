---
title: Process Scheduling
machine_translated: true
chapter: 02-prozesse
lesson: 02-08-prozess-scheduling
order: 8
---
Process scheduling is an important task of operating systems, which aims to divide the available resources, in particular the CPU time, efficiently among competing processes. The process scheduler is the component of the operating system that decides which process gets the CPU assigned when and for how long. These decisions have a major influence on the overall performance and efficiency of the system.

The goals of process scheduling vary depending on the type of system:

- For all systems: fairness, policy enforcement, and balance
- For batch processing systems: maximization of throughput and minimization of turnaround time
- For interactive systems: minimization of response time and assurance of proportionality
- For real-time systems: meeting deadlines and predictability

It is important to note that, according to the "No Free Lunch Theorem" (Wolpert/Macready 1997), there is no universally optimal scheduling algorithm that is equally suitable for all use cases. Therefore, scheduling strategies must be adapted to the specific requirements of the respective system.

### Scheduling Algorithms

In this section, we look at some simple (or even historical) scheduling algorithms in order to get a feel for how the algorithms work and which fundamental problems the algorithms have to solve.

#### First-Come First-Served (FCFS)

The FCFS algorithm is a simple, non-preemptive scheduling algorithm. Processes are simply processed in the order of their arrival in the ready queue (queue of processes ready to run). People know this algorithm from their everyday lives, e. g. when waiting at the checkout in the supermarket. Although FCFS is simple to implement, it has the disadvantage that even processes that run only briefly may have to wait a long time for their execution if they are queued behind a long process. This can lead to an inefficient use of the CPU, especially if I/O-intensive processes follow CPU-intensive processes, because during the time in which the I/O-intensive process waits for hardware, another process could be computing. So it is not only the overall throughput of the computing time that is suboptimal; the other hardware resources are also not utilized optimally.

#### Shortest Job First (SJF)

SJF is a non-preemptive algorithm that selects the process with the shortest expected execution time next. This approach minimizes the average waiting time for a given set of processes. However, SJF requires that the execution times of the processes be known in advance, which in practice is often not the case (typically only on batch processing systems such as mainframe computers; in real-time systems, the preemptive variant Shortest Remaining Time Next is used instead, see the next lesson). In addition, there is the danger that processes with a long execution time starve if shorter jobs keep arriving. SJF alone is therefore almost never practical, unless rules, for example, limit the maximum waiting time.

:::image{src="../media/scheduling-gantt.svg" alt="Gantt chart: FCFS with long convoy waiting time compared to SJF with short jobs first" caption="Why SJF results in a smaller mean waiting time than FCFS (example values)"}:::

:::quiz{src="02-08-prozess-scheduling.quiz.json"}:::