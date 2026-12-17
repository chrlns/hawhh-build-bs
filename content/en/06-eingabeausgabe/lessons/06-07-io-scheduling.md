---
title: I/O Scheduling and Optimization
chapter: 06-eingabeausgabe
lesson: 06-07-io-scheduling
order: 7
machine_translated: true
---
The efficient management of input/output operations is another aspect of operating systems. I/O scheduling and optimization aim to improve the performance of the overall system by minimizing the latency, maximizing the throughput, and optimizing the resource usage.

### Fundamentals of I/O Scheduling

I/O scheduling refers to the order in which input and output requests are processed. An effective I/O scheduler must consider various, often competing goals:

- Minimizing the seek time (for mechanical hard disks)
- Prioritizing time-critical requests
- Fairness between different processes
- Maximizing the overall throughput
- Meeting timing conditions

### I/O Scheduling Algorithms

There exist various algorithms for I/O scheduling, which are used depending on the use case and the hardware properties. Classic approaches are:

#### First-Come, First-Served (FCFS)

The simplest approach processes requests in the order of their arrival. Although fair, FCFS can lead to suboptimal performance, in particular with mechanical hard disks, since it does not take the spatial locality into account.

#### Shortest Seek Time First (SSTF)

This algorithm selects the request that requires the shortest seek time from the current position of the read head. SSTF can increase the throughput, but carries the risk of starvation of requests for distant sectors.

#### SCAN (Elevator Algorithm)

The SCAN algorithm moves the read head across the disk in one direction, servicing all requests along the way, before it reverses the direction. This reduces the average waiting time and prevents starvation.

#### C-SCAN (Circular SCAN)

A variation of SCAN in which the read head returns directly to the beginning after reaching the outermost track, without servicing requests on the way back. This leads to a more uniform waiting time for all tracks.

### Optimization Techniques

In addition to scheduling, there are further techniques for optimizing I/O performance:

#### Caching and Buffering

By storing frequently accessed data in the main memory, repeated accesses to slower storage media can be avoided. The Linux kernel uses, for example, a cache to keep file contents and metadata in RAM in advance.

#### Read-Ahead and Write-Back

Read-ahead techniques anticipate future read accesses and load data into the cache proactively. Write-back delays writing to the hard disk in order to bundle multiple write operations and reduce the number of physical I/O operations.

#### I/O Merging and Sorting

Adjacent or overlapping I/O requests can be combined in order to reduce the number of physical accesses. Sorting arranges the requests according to their physical position on the storage medium in order to minimize the seek time.

### Linux I/O Scheduler

The Linux kernel offers several I/O schedulers, which can be selected depending on the workload and the hardware properties:

- CFQ (Completely Fair Queuing): Divides the available I/O bandwidth fairly among all processes.
- Deadline: Guarantees a maximum latency for read and write requests.
- NOOP: A simple FIFO scheduler that is mainly used for solid-state drives (SSDs).

The choice of the optimal scheduler depends on factors such as the type of storage medium, the workload characteristics, and the requirements of the applications.

:::quiz{src="06-07-io-scheduling.quiz.json"}:::