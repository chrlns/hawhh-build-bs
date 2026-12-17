---
title: Technical Building Blocks of Virtualization
chapter: 08-virtualisierung
lesson: 08-03-bausteine
order: 3
machine_translated: true
---
### Virtual CPU

A virtual CPU (VCPU) represents a CPU state for a VM. The VMM switches from the VM process to a VCPU state during the context switch. One VCPU per VM means that one VM process runs on the host per VM.

### Trap-and-Emulate

Trap-and-emulate is a mechanism that allows a VM to execute kernel-mode code for its guest operating system. The VM process typically runs in user mode on the host. When the VM executes privileged code that requires the physical kernel mode, this causes a fault on the host that is intercepted via a trap in the VMM. The VMM then emulates the privileged instruction and updates the VCPU.

### Binary Translation

Binary translation is a method in which the VMM replaces privileged instructions of the guest system with unprivileged instructions that modify the VCPU state as desired. To do so, the VMM must intervene in the execution of the VCPU. Caching can improve the performance here.

### Nested Page Tables (NPTs)

Nested page tables, also known as second level address translation (SLAT), are a method in which the CPU supports an additional paging level that is transparent to guest operating systems. Without CPU support, they are referred to as shadow page tables. With CPU support, they are referred to as extended page tables (EPT).

:::quiz{src="08-03-bausteine.quiz.json"}:::