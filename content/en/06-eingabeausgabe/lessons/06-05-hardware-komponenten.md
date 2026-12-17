---
title: Remarks on Individual Hardware Components
chapter: 06-eingabeausgabe
lesson: 06-05-hardware-komponenten
order: 5
machine_translated: true
---
Examining specific hardware components is important for understanding modern operating systems, since these components significantly influence the performance and functionality of the overall system. In this section, we will deal with fixed storage, clocks and timers, as well as output devices, and discuss their significance for operating systems.

### Fixed Storage

Fixed storage forms the backbone of persistent data storage in computer systems. They can be roughly divided into two categories: mechanical hard disks and solid-state drives (SSDs).

#### Mechanical Hard Disks

Mechanical hard disks, also known as hard disk drives (HDDs), are based on rotating magnetic platters. Data is accessed via movable read/write heads, which leads to characteristic access times and transfer rates that are limited by the mechanics.

Accessing hard disks requires complex algorithms that must take into account factors such as track position, sector number, and head movements. Operating systems often implement scheduling algorithms such as SCAN or C-SCAN in order to optimize the efficiency of hard disk accesses.

#### Solid-State Drives (SSDs)

Solid-state drives represent a newer generation of storage media that are based on flash memory technology. In contrast to HDDs, SSDs have no moving parts, which leads to significantly lower access times and higher transfer rates.

SSDs offer random access to data, which simplifies the implementation of access mechanisms. However, they also pose new challenges for the operating system, in particular in the area of wear leveling. Since memory cells in SSDs have a limited number of write cycles, controller algorithms must ensure a homogeneous distribution of the write accesses in order to maximize the lifetime of the medium.

### Clocks and Timers

Clocks and timers are of decisive importance for the following aspects of the operating system:

- Process scheduling: Time slices for processes are controlled by timers.
- Management of waiting times for hardware resources
- Control of the refresh rate in graphical output
- Synchronization of processes and threads
- Balancing of queues in the system

Operating systems distinguish here between absolute time (system time) and relative time (time intervals for specific operations).

#### Implementation in Linux

In the Linux kernel, time is measured primarily by the system timer interrupt. This interrupt is triggered with a fixed frequency, which is referred to as the *tick rate* and is defined by the constant HZ. Typical values for HZ lie between 100 and 1000 Hz, depending on the system architecture and configuration.

The timer interrupt fulfills several important tasks:

- Updating the system uptime and the system clock
- Balancing the run queues on multiprocessor systems
- Checking the time slices of processes and initiating task switches
- Starting other, software-based timers
- Updating system statistics

The choice of the optimal tick rate is a compromise between the accuracy of time measurement and system overhead caused by frequent interrupts. With a high tick rate, the timers run more accurately and the system reacts more interactively to external inputs; the overall throughput, however, will be lower due to the higher interrupt overhead. With a low tick rate, timers run increasingly inaccurately and the system no longer reacts so interactively. On the other hand, the overall throughput will be higher for compute-intensive processes.

:::quiz{src="06-05-hardware-komponenten.quiz.json"}:::