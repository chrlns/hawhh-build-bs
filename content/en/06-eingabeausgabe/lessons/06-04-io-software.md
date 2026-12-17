---
title: Fundamentals of I/O Software
chapter: 06-eingabeausgabe
lesson: 06-04-io-software
order: 4
machine_translated: true
---
The input/output software forms an interface between the hardware and the application programs in an operating system. It abstracts the complexity of the underlying hardware and offers a uniform interface for application programs, while at the same time ensuring the efficient use of the resources.

### Goals and Layers of the I/O Software

The primary goals of the input/output software include:

- Providing a uniform interface to the hardware in order to simplify programming
- Efficient management of the resources and enabling parallel accesses
- Ensuring security aspects
- Optimizing device utilization while simultaneously minimizing the load on central resources such as CPU and memory

The input/output software is divided into several layers, with each layer fulfilling specific tasks and building on the layers beneath it. A typical layered architecture could look as follows:

From bottom to top:
1. Hardware layer (physical devices and controllers)
2. Interrupt handler
3. Device driver
4. Device-independent I/O software
5. User processes and applications

:::image{src="../media/io-schichten.svg" alt="Layer model of the I/O software: application, device-independent layer, device driver, controller, physical device" caption="The layers of the input/output software from top to bottom"}:::

### Interrupts and Their Handling

Interrupts are asynchronous interruptions of the normal CPU program flow and play a central role in the efficient management of I/O operations. The sequence of an interrupt handling typically comprises the following steps:

1. A device signals an interrupt via the Programmable Interrupt Controller (PIC).
2. The CPU interrupts its current execution and saves its state.
3. The corresponding interrupt handler is executed.
4. After completion of the handling, the CPU state is restored.
5. Normal execution is resumed.

Interrupts enable the operating system to react quickly to events, without having to constantly query the status of devices (polling).

### Device Drivers

Device drivers are special software components that act as an interface between the operating system and specific hardware devices. They have the following main tasks:

- Initialization of the I/O device at system startup
- Preparation and activation of I/O operations
- Reacting to device interrupts
- Error handling

Device drivers can be implemented as separate processes or as operating-system-internal functions. Their integration into the operating system can be done by integration into the kernel, loading at system startup, or dynamic loading at runtime.

In Linux, device drivers are frequently implemented as kernel modules. Such a module can be loaded into the running kernel with the commands `insmod` or `modprobe`.

### The UNIX I/O Concept

The UNIX I/O concept is characterized by comparative simplicity and consistency. Essential features are:

- Integration of all devices into the file system as *special files* (in the directory `/dev/`)
- Use of standard functions such as `open()`, `close()`, `read()`, `write()` for device access
- An additional `ioctl()` function for device-specific operations
- Access via special inodes with major and minor device numbers for identifying device type and instance

:::quiz{src="06-04-io-software.quiz.json"}:::