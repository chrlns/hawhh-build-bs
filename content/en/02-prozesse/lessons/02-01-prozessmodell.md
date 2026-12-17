---
title: Process Model
machine_translated: true
chapter: 02-prozesse
lesson: 02-01-prozessmodell
order: 1
---
## Overview

Processes are a fundamental concept in modern operating systems and form the basis for the execution of programs, which is ultimately the main task of computer systems.

We begin with a look at the process model, which represents the abstraction of a running program. Subsequently, we examine the various states that a process can pass through during its lifecycle, as well as the mechanisms for process creation.

A focus lies on the concept of threads, which, as lightweight processes, enable an efficient parallelization within a process.

The implementation of processes and threads in various operating systems, in particular in Unix/Linux and Windows, is also covered. This gives us insights into the practical aspects of process management in real systems.

Finally, we devote ourselves to the topic of process scheduling. We will present various scheduling algorithms and evaluate their suitability for different scenarios. Special attention will be given to the Completely Fair Scheduler (CFS), which is used in modern Linux systems.

### Process as an Abstraction

A process represents an abstraction in modern operating systems. It can be defined as a program in execution, that is, an active instance of a program that is running on a computer. A program can therefore be active in several processes. Looking at it further, a process is a unit that can be assigned processor time and that is executed by the processor.

This unit of activity can be characterized by several components:

- a thread of execution, represented by the program counter, which refers to the instruction that is currently (or next) to be executed,
- a state that results from the contents of the processor registers and various system tables,
- as well as assigned resources such as CPU time, main memory, and open files (resources).

The abstraction of the process enables the operating system to execute several programs quasi-parallel by dynamically dividing the available resources (in particular the CPU) among the active processes. This is the basis for the concept of multiprogramming.

:::quiz{src="02-01-prozessmodell.quiz.json"}:::