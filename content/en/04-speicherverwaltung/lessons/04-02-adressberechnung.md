---
title: Address Calculation
chapter: 04-speicherverwaltung
lesson: 04-02-adressberechnung
order: 2
machine_translated: true
---
### Address Calculation

In address calculation, a distinction is made between logical (virtual) and physical addresses. Logical addresses are references to memory locations without their real main memory address being known. A translation into physical addresses must be performed by the system (operating system or hardware). Physical addresses, in contrast, are the absolute addresses of memory locations in the real main memory.

The dynamic address translation at runtime is a central task of the memory management unit (MMU). In most computer systems, the MMU is now part of the CPU. It maps logical addresses to real main memory addresses.

A *historical* method of address translation used base and limit registers. The base register contains the start address of the process memory area. The real address is calculated by adding the logical address to the value of the base register. The limit register defines the end address of the process memory area and serves to check for protection violations.

The process of compiling, linking, and loading a program into main memory illustrates the various stages of address calculation. The compiler first generates logical addresses for the individual program modules. The linker combines these modules and produces a uniform logical address space. Only when the program is loaded are the logical addresses mapped to real main memory addresses by setting the base register.
These comparatively simple methods were replaced by the concept of virtual memory.

### Simple Allocation and Release Methods

There are various (partly historical) methods for the allocation and release of main memory. In fixed partitioning, the main memory is divided into a fixed number of partitions. Each process occupies exactly one partition. This enables simple management, but often leads to inefficient memory usage due to internal fragmentation. There are variants with uniform or different partition sizes.

Dynamic partitioning is more flexible. Here, partitions are adapted to the processes in variable number and size. This enables more efficient memory usage, but requires more complex management algorithms. Important placement strategies are first-fit (first partition that fits), next-fit (next fitting partition from the last allocation), and best-fit (partition with the smallest fragmentation).

*[in work]*

### Implementation Aspects

Various techniques are used in the implementation of memory management. One possibility is the use of bitmaps, in which each memory unit is assigned a bit that indicates its occupancy state. This enables a compact representation, but makes the search for contiguous free areas more difficult.

An alternative implementation uses linked lists ("free area lists"). Here, in a doubly linked list, the start address and length are stored for each free memory area. This facilitates the management of contiguous free areas, but requires more management effort when changes occur.

*[in work]*

An important aspect of memory management is the swapping out of processes. If not all processes can be kept in main memory at the same time, mechanisms for temporary swapping out to secondary storage must be implemented (swapping).

The most advanced (and today most common) method is virtual memory, which enables automatic, transparent to the programmer, partitioning and swapping out of process parts.