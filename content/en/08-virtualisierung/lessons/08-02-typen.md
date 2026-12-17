---
title: Types of Virtualization
chapter: 08-virtualisierung
lesson: 08-02-typen
order: 2
machine_translated: true
---
### Type-0 Hypervisor

A type-0 hypervisor is a hardware-based implementation that is embedded directly in the firmware and is not realized as software. This type of hypervisor enables the partitioning of a system into several virtual systems with dedicated CPUs, separate memory, and their own I/O devices.

### Type-1 Hypervisor

A type-1 hypervisor runs directly on the hardware in kernel mode and implements its own device drivers. It provides CPU scheduling, memory management, and I/O management and enables the execution of several guest operating systems that do not notice that they are virtualized.

### Type-2 Hypervisor

A type-2 hypervisor runs as an application process on the host operating system. Neither the host operating system nor the guest operating system knows that virtualization is taking place. This type of hypervisor tends to have worse overall performance compared to type-0 or type-1 hypervisors and requires administrative privileges in order to use hardware-assist features.

:::image{src="../media/vmm-typen.svg" alt="Stack comparison: Type 1 (bare metal) with hypervisor directly on the hardware, Type 2 (hosted) with hypervisor as an application above the host operating system" caption="Type-1 (bare metal) and type-2 hypervisors (hosted) compared"}:::

### Paravirtualization

Paravirtualization presents guest operating systems with a similar but not identical hardware system. Guest operating systems must be specially adapted in order to run on virtual hardware. This method uses simple, efficient device abstractions and shared memory buffers between guest and VMM.

### Programming-Environment Virtualization

Programming languages such as Java are designed to run in a tailored virtual environment. The Java Virtual Machine (JVM) provides specific methods for security management and memory management and enables platform-independent execution of programs.

### Emulation

Emulation is a method for running programs on a hardware architecture other than the one originally intended. Every instruction of the guest system is translated into the language of the target hardware. This method is slow and can be about 10 times slower than native execution.

### Application Container

Containers are a method for isolating applications within a host system. They are more lightweight than other virtualization methods and require fewer system resources. Containers can be started and stopped quickly, similar to processes. Examples are FreeBSD Jails, Solaris Zones, and Linux LXC.

Similar, even more lightweight container solutions such as Docker or Podman use similar virtualization methods and allow network services such as web servers to be effectively shielded from the host system, for example.

:::quiz{src="08-02-typen.quiz.json"}:::