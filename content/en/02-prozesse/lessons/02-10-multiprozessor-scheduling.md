---
title: Multiprocessor Scheduling
machine_translated: true
chapter: 02-prozesse
lesson: 02-10-multiprozessor-scheduling
order: 10
---
The scheduling algorithms considered so far assumed that the CPU is a single resource that is either occupied or not occupied. However, this usually does not correspond to reality, since by now even microcontrollers are equipped with several CPU cores. In the simplest case, these are two or more identical CPU cores, so the CPU resource is multiplied. The scheduler must now distribute the processes ready to run across several cores in such a way that they are utilized evenly. If necessary, running processes must also be moved to another core. In doing so, the scheduler must also take into account the efficiency of the processor caches, which may become invalid when moving to another core. In addition, the power consumption (important in particular for mobile devices) and the waste heat must be considered, since the latter is increasingly often the performance-limiting factor in computer systems.

More complex CPUs for desktop systems or mobile devices feature several types of CPU cores, for example, weaker cores that require little power and strong cores for maximum performance requirements. So it is certainly a challenge to get the different requirements under one hat on heterogeneous CPU cores.

### Symmetric Multiprocessing (SMP)

*[work in progress]*

### Time Sharing with Shared Priority Queues

With this approach, the system uses a single, common ready queue with priority queues for all available CPUs. As soon as a CPU becomes free, it is assigned the process (or thread) with the highest priority from the common queue.

This method offers the advantage of a simple implementation and a good load distribution, since all CPUs can access the entire pool of available processes with equal rights. However, it can lead to problems if processes frequently switch between different CPUs, which can impair cache efficiency. A common queue is also unfavorable in systems with heterogeneous CPU cores.

### Time Sharing with Own Priority Queues

In contrast to the previous approach, with this method each CPU has its own priority queues. Upon creation, a process (or thread) is initially assigned to a specific CPU, typically the one with the shortest queue.

A significant advantage of this approach is the improved cache affinity, since processes are usually executed on the same CPU and can thus benefit from data already present in the cache. To ensure an even utilization, a CPU is allowed to "steal" processes from other CPUs (work stealing) if its own queues are completely empty.