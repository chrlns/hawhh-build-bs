---
title: Fundamentals
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
machine_translated: true
---
## Overview

The efficient management of main memory as the most important resource next to the processor is an important task of an operating system. In this chapter, we will deal in depth with the concepts and techniques of memory management in modern operating systems.

We begin with the basic requirements on main memory management and examine various methods of address calculation. In doing so, we will see how the concepts of logical and physical addresses have evolved and what role the memory management unit (MMU) plays in address translation.

A focal point of the chapter is the concept of virtual memory, which makes it possible to run programs that are larger than the available physical main memory. We will examine the paging method in detail, including the working principles of page tables and the translation lookaside buffer (TLB).

We will devote special attention to the various strategies for managing virtual memory, in particular replacement and memory allocation strategies. We will discuss how these strategies affect the performance of the system and how phenomena such as thrashing can be avoided.

Finally, we take a look at the practical implementation of memory management in common operating systems such as Unix and Windows.

### Thrashing

Thrashing is a state in which a system spends most of its time only swapping pages out and in again instead of doing useful work. It arises when the combined working sets of all active processes exceed the physical main memory: page faults increase, the system keeps swapping out, the fault rate increases again — a vicious circle. Typical symptoms are a high swap rate combined with low CPU utilization. Countermeasures are load controlling (reducing the active processes, e. g. by suspending them) as well as the working-set and page-fault-frequency models, in which the page fault rate is observed and the memory allocation is adjusted accordingly.

### Requirements on Main Memory Management

Main memory management in modern operating systems must meet several central requirements. An essential task is the automatic allocation and release of main memory for processes. This relieves the programmer from manual memory management and increases the efficiency of memory usage. Another important requirement is the relocatability (relocation) of program code in main memory. This enables flexible use of the available memory but, however, requires dynamic address calculation at runtime.

The encapsulation of each process through separate address spaces is also essential in order to ensure protection and access control. This prevents processes from accessing the memory area of other processes without authorization. Finally, main memory management must also support the automatic swapping out of processes. This makes it possible to keep more processes in the system at the same time than physical main memory is available for.

:::quiz{src="04-01-grundlagen.quiz.json"}:::