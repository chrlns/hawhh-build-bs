---
title: Microkernels
chapter: 01-einfuehrung
lesson: 01-10-mikrokerne
order: 10
machine_translated: true
---
### Microkernels

As a reaction to the disadvantages of monolithic systems, the microkernel approach emerged. In this structure, the kernel contains only the minimally necessary functions, while the greater part of the operating system services is outsourced to user mode.

The microkernel is typically responsible for fundamental tasks such as process management, simple inter-process communication, and basic memory management. Other services such as file systems, device drivers, and network protocols run as separate processes in user mode (or in a mode with reduced privileges, such as Ring 1/2 in the x86 architecture).

This modular structure offers several advantages. It improves system stability, since a fault in one service does not necessarily impair the entire system. For example, a crashed service can simply be restarted by the kernel. Services run in isolation; access from one service to another is only possible via defined interfaces. In addition, the modular structure makes the system easier to extend and to maintain, since components can be exchanged or updated more easily.

The price for this flexibility, however, is often lower performance compared to the monolithic kernel due to the overhead from frequent context switches (i.e. the switch between running programs) and inter-process communication (communication between running programs). Switching between different privilege levels, e.g. between Ring 0 and Ring 3, was unfavorable from a performance point of view in old processor architectures, because in many cases caches had to be invalidated during these switches so that data from one privilege level would not become visible in another by accident. Thanks to marking (tagging) of cache lines, this is usually no longer necessary today (ARM 2009).

Well-known examples of microkernel systems are MINIX[^fn1] and GNU Hurd[^fn2].

### Client-Server Model

The client-server model extends the microkernel concept and is particularly suitable for distributed systems and large cluster computers. In this structure, the system is based on a microkernel, but services can be provided over a network.

This architecture enables high scalability and flexibility, since services can be added or removed dynamically and can even be distributed across several physical machines. It is particularly well suited for applications in distributed environments and cloud computing scenarios.

The challenges of this model lie in the complexity of the communication and synchronization between the distributed components as well as in the definitely higher latencies of network communication.


[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/

:::quiz{src="01-10-mikrokerne.quiz.json"}:::