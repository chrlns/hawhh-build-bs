---
title: Operating System Concepts
chapter: 01-einfuehrung
lesson: 01-07-konzepte
order: 7
machine_translated: true
---
Modern operating systems are based on a number of fundamental concepts that have evolved over time. They form the basis for the complex software systems that we use today. In this section, we will take a closer look at the most important components of an operating system and their functions.

### Components of the Operating System

A modern operating system consists of several components that work together to manage the hardware and to provide an interface for application programs. The main components include the kernel, the shell, drivers, and various schedulers or managers.

The **kernel** forms the heart of the operating system and operates in privileged kernel mode with direct access to the hardware. It is responsible for fundamental tasks such as process management, memory management, and the coordination of input and output operations. The kernel ensures that the various parts of the system work together smoothly and that the resources are used efficiently.

:::info{title="Kernel Mode and User Mode"}
Switching between kernel mode and user mode is the task of the kernel. In kernel mode, the executing code in principle has full access to the hardware and can influence all aspects of program execution and memory management. It is easy to understand that this mode is not intended for the execution of application programs. The user mode is intended for that.

On x86 CPUs (and also on other architectures), different protection levels are available, from Ring 0 (most privileged) to Ring 3 (least privileged). Theoretically, the operating system could use these four levels to define different protection classes for the processes. In practice, all modern operating systems use only Ring 0 (for the kernel) and Ring 3 (for application programs). Switching between these levels costs some computing effort during operation.
:::

The **shell** serves as the user interface and can be either graphical (GUI) or line-based (command-line interpreter, console, see figure fish-shell). It receives commands from the user, interprets them, and starts or stops processes accordingly. The shell plays a decisive role in the interaction between user and system and often provides tools for system administration and the automation of tasks.

:::image{src="images/fish-shell" alt="A text-based shell" caption="A text-based shell"}:::

**Drivers** are special software components that enable the communication between the operating system and specific hardware. They abstract the complexity of the hardware interfaces and provide the operating system with a uniform interface. If the manufacturer of the hardware provides the driver, the operating system does not have to worry about the individual details of the specific hardware, but can use a common interface, e.g. USB or PCI.

**Schedulers** and various **managers** are responsible for the efficient allocation and management of system resources such as CPU time, main memory, and input/output devices. They play a decisive role in ensuring system performance and stability.

:::quiz{src="01-07-konzepte.quiz.json"}:::