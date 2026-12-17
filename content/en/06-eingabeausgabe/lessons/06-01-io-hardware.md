---
title: Fundamentals of I/O Hardware
chapter: 06-eingabeausgabe
lesson: 06-01-io-hardware
order: 1
machine_translated: true
---
## Overview

Input/output operations form the interface between the abstract world of software applications and the physical reality of hardware components. This chapter is devoted to the complex interaction between the operating system, application software, and the various input and output devices of a computer system.

We begin with a look at the basic I/O hardware. Here we distinguish between block-oriented and character-oriented devices, and examine the role of controllers as intermediaries between the operating system and peripheral devices. Special attention is given to the various access techniques, including port-based access, memory-mapped I/O, and Direct Memory Access (DMA).

Next, we turn to the software aspects of input/output management. We analyze the goals and the layered architecture of the I/O software and consider different implementation strategies such as programmed I/O and interrupt-driven I/O. The central role of device drivers and the UNIX I/O concept are also discussed in detail.

Then we take a look at a few hardware components that are of particular significance for input and output. These include fixed storage, both in the form of mechanical hard disks and modern solid-state drives, as well as clocks and timers, which are indispensable for the time-based control of the operating system. In the area of output devices, we consider both traditional text-mode output and modern graphical user interfaces as well as the complex architecture of modern graphics cards.

Finally, we devote ourselves to the challenges of I/O scheduling and the optimization strategies that modern operating systems employ to ensure an efficient and fair use of the input and output resources.

Input and output (I/O) is an elementary component of every computer system and enables the interaction between the computer and its environment. The operating system plays a central role here as the manager of the hardware, in that it initializes it, controls accesses, and ensures a secure as well as fair distribution of the resources.

### Input and Output Devices

Input and output devices can be classified from a programming perspective into different classes. Input devices include, for example, peripheral devices such as keyboards, mice, and sensors, while displays, printers, and robot arms represent typical output devices (okay, robot arms are perhaps not so typical yet). Storage devices such as hard disks or DVDs can be used for both input and output. A rough classification distinguishes between block-oriented devices (Block Devices) and character-oriented devices (Character Devices), although there are also devices that cannot be assigned unambiguously.

:::quiz{src="06-01-io-hardware.quiz.json"}:::