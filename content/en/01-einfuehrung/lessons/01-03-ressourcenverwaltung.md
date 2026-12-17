---
title: Resource Management
chapter: 01-einfuehrung
lesson: 01-03-ressourcenverwaltung
order: 3
machine_translated: true
---
### Resource Management

Another central aspect of an operating system is the efficient management of the available hardware resources (Tanenbaum 1995, p. 7). This includes:

- CPU scheduling
- Memory management (main memory and secondary storage)
- Management of input and output devices (hardware in general)
- Coordination of competing processes and threads

The operating system must ensure that the limited resources of the computer system are used efficiently. It decides which program may access which resources when, and it ensures a fair distribution of the resources among the running programs.

An illustrative example of resource management is the execution of several programs simultaneously. The operating system must decide how the CPU time is divided among the programs, how the available main memory is allocated, and how conflicts arising from simultaneous accesses to hardware components are resolved.

Through this comprehensive resource management, the operating system enables the efficient and parallel operation of several programs on a single computer system, which forms the basis for modern multitasking systems (Silberschatz et al. 2018). The further development of operating systems therefore took place out of the simple necessity, because otherwise the increasingly complex hardware could not be used in a meaningful way. This is one reason to take a brief look at the history of operating systems.

:::quiz{src="01-03-ressourcenverwaltung.quiz.json"}:::