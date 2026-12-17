---
title: What Is an Operating System?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
machine_translated: true
---
## Overview

Operating systems form the foundation of modern computer systems and thus play a central role in information technology. They act as often invisible intermediaries, as an interface between a computer's hardware and the application programs that run on it. In this introductory chapter, we will explore the fundamental concepts, functions, and structures of operating systems, in particular of the operating system kernels.

We begin with a look at the question *What is an operating system?* in order to develop an understanding of the tasks and the significance of this complex software. Subsequently, we will take a look at the decidedly fascinating history of operating systems, which is closely linked to the development of computer technology.

We will also get to know various structures (or architectures) of operating system kernels, from monolithic systems to microkernels.

Finally, in this chapter we will deal with the fundamentals of Linux, one of the most important and most widespread operating system kernels of the present day. This will not only deepen our understanding of the practical application of operating system concepts, but also create a foundation for the lab exercises.

In the further course of this document, we will deal with the fundamental concepts that underlie all modern operating systems. These include topics such as process management, memory management, file systems, security aspects, and virtualization.

:::info{title="Notes on the Implementation of Operating Systems"}
This document is not an implementation guide for a new operating system. Nevertheless, it is certainly interesting to take a look under the hood of operating systems. We will do this in the course of the document, literally within these text boxes, whenever it fits the topic.
:::

:::try{title="Notes on Applying"}
In the course of the document, there are practical things here and there that you can try out directly. I present them in these text boxes.

When shell commands are given, pay attention to the first character:
`# Dies ist ein Befehl, der root-Rechte erfordert` and
`$ dies ist ein Befehl, der nur normale Benutzerrechte erfordert`.
:::

Presumably every person who has used a non-trivial technical device has already come into contact with an operating system and possibly has a certain idea of it. That is reason enough for us to take a closer look at a definition and the task areas of operating systems.

### Definition and Tasks

An operating system is complex software that acts as an interface between a computer's hardware and the application programs (Tanenbaum/Woodhull 2006, p. 4 ff.; Tanenbaum 1995, p. 5 ff.). Complexity is not a necessary condition for an operating system, but results from the central tasks that it must fulfill:

- Initialization and management or organization of the hardware resources
- Provision of a uniform interface for application programs
- Coordination of concurrently running processes (applications)
- Ensuring system security and data protection

The operating system thus forms the basic software layer that enables a computer to operate and that controls the execution of applications and tasks.

:::quiz{src="01-01-was-ist-ein-betriebssystem.quiz.json"}:::