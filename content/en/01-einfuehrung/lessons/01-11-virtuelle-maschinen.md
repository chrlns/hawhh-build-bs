---
title: Virtual Machines
chapter: 01-einfuehrung
lesson: 01-11-virtuelle-maschinen
order: 11
machine_translated: true
---
### Virtual Machines

Virtual machines provide an abstraction layer above the physical hardware and enable the simultaneous execution of several operating systems on one physical host. A hypervisor (or virtual machine monitor) manages the resource allocation between the different virtual machines.

This approach offers considerable advantages in terms of isolation and resource utilization. Different operating systems can run side by side on the same hardware without affecting one another. This is particularly useful in server environments, where it enables an efficient consolidation of resources.

The challenges of virtual machines lie in the overhead from the additional abstraction layer and in the complex resource management and scheduling by the hypervisor. We will deal with the topic of virtualization in [Chapter 8: Virtualization](../../pages/08-virtualisierung/08-01-vorteile.html).

### Hybrid Approaches

In practice, many modern operating systems use hybrid approaches that combine properties of different structures. The Linux kernel, for example, although originally conceived as monolithic, has taken on some properties of a modular system through the introduction of loadable kernel modules.

Windows NT and macOS (Darwin) are further examples of hybrid kernels that try to exploit the advantages of different approaches. They combine a small kernel with additional services that run partly in kernel mode and partly in user mode.

These hybrid approaches aim at a compromise between performance, flexibility, and maintainability. They make it possible to exploit the advantages of different structures while minimizing their respective disadvantages at the same time.

The choice of the operating system structure depends on various factors, including the target platform, the performance requirements, and the desired flexibility. Each approach has its specific strengths and weaknesses.
An operating system for a firmly defined computer system, e.g. an embedded design, perhaps with few resources, may be operated more sensibly with a firmly defined monolithic kernel than with a flexible but more complex microkernel.

:::quiz{src="01-11-virtuelle-maschinen.quiz.json"}:::