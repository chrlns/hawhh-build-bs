---
title: Introduction and Fundamentals
chapter: 03-synchronisation
lesson: 03-01-grundlagen
order: 1
machine_translated: true
---
## Overview

In modern operating systems, many processes run concurrently and compete for shared resources. This concurrency brings considerable challenges: How can access to shared resources be regulated? How can problems that can arise from simultaneous access be avoided? And what must be done when conflicts do occur?

This chapter deals with the fundamental concepts and mechanisms for the synchronization of processes and threads, as well as with the problem of deadlocks. We begin with an introduction to the problem and consider basic concepts such as critical sections and race conditions. Then we examine various approaches, ranging from simple techniques such as busy waiting to advanced concepts such as semaphores, barriers, and monitors.

A particular focus is on the practical implementation of these concepts in real operating systems. We will look at both the synchronization mechanisms of UNIX-based systems and those of Windows. In doing so, we will discuss specific implementations such as signals, pipes, shared memory, and message queues.

Finally, we devote ourselves to the topic of deadlocks. We will examine how deadlocks arise, which conditions must be fulfilled for them, and what strategies exist for preventing, avoiding, or recovering from deadlocks.

In modern operating systems, the management of competing processes and threads is a central challenge. The need for synchronization arises from the fact that multiple processes or threads compete for shared resources simultaneously or must cooperate in a coordinated manner. This leads to complex scenarios in which the correct order of operations and exclusive access to shared data must be ensured.

The main problems that synchronization mechanisms address are:

- Mutual Exclusion: Ensuring that only one process or thread accesses a shared resource at a given point in time.
- Sequencing control in the presence of dependencies: Guaranteeing that certain operations are executed in a predefined order.
- Process communication: Enabling controlled data exchange between processes or threads.

The challenge consists in solving these problems efficiently without impairing system performance or causing undesirable side effects such as deadlocks or livelocks.

### Critical Sections

A critical section is a code region in which a process or thread accesses shared resources. To maintain data integrity and avoid inconsistencies, it must be ensured that at any point in time at most one process is inside a critical section.

:::image{src="../media/kritischer-abschnitt.svg" alt="Three processes access a critical section through a synchronization point" caption="Critical section: Synchronization ensures that only one process accesses it at a time"}:::

:::quiz{src="03-01-grundlagen.quiz.json"}:::