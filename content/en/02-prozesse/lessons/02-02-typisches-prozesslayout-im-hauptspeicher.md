---
title: Typical Process Layout in Main Memory
machine_translated: true
chapter: 02-prozesse
lesson: 02-02-typisches-prozesslayout-im-hauptspeicher
order: 2
---
### Typical Process Layout in Main Memory

Each process is assigned an address space in main memory. Typically, this is a *virtual address space* (see the section Virtual Memory), which provides a separate and complete address space for each process. The layout of a process in main memory usually follows a specific structure that comprises various segments.

This segmentation serves the efficient management of process memory and supports important concepts such as data protection and memory isolation between different processes. We will look at memory management in more detail in the chapter Memory Management.

A typical process layout consists of the following segments:

- Program code (Text/Code segment): Contains the executable instructions of the program, read-only, but executable memory
- Data (Data segment): Includes global variables and static data, initialized and uninitialized (BSS segment)
- Heap (Heap segment): Area for memory dynamically allocated at runtime (`malloc()` and `free()`)
- Stack (Stack segment): Stores local variables, call and function parameters, and return addresses, as well as program arguments and environment variables
- Memory-mapped regions: Areas in which, for example, large files or library functions can be mapped in

The program code area is usually read-only, while the other segments are both readable and writable. In addition, segments can be marked as executable or non-executable depending on the processor architecture. This can increase security, since, for example, code smuggled into the stack cannot be executed (see the chapter [Security Aspects](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

On some architectures, the heap grows from low to high addresses, while the stack grows in the opposite direction (see the figure Typical Memory Layout for C Programs).

:::image{src="../media/prozesslayout.svg" alt="Simplified process layout: stack at the top, heap, data, program code at the bottom" caption="Simplified overview image of the process layout"}:::

:::image{src="images/Memory-Layout-of-C-Program.png" alt="Typical memory layout for C programs (Source: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)" caption="Typical memory layout for C programs (Source: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)}:::

### Implementing Processes: Process Table / Process Control Block (PCB)

The management of processes by the operating system is done by means of special data structures, in particular the process table and the process control block (PCB). The process table contains an entry for each active process that refers to the corresponding PCB. The process control block is a complex data structure that stores all relevant information about a process.

In a typical Unix system, the PCB contains, among others, the following fields:

- Process ID (PID), parent PID (PPID), user ID (UID), group ID (GID)
- Process state (Running, Ready, Blocked, etc.) and priority
- Memory management (pointers to text, data, and stack segments, page tables)
- File management (File Descriptor Table, working directory, root directory)
- Context information (register contents from the last context switch, program counter, stack pointer, FPU state)
- Scheduling information (time quantum, last execution time, CPU time)
- Signal handling (signal masks, pending signals)
- Process group ID
- Accounting information (CPU time, real time, child process times)

:::quiz{src="02-02-typisches-prozesslayout-im-hauptspeicher.quiz.json"}:::