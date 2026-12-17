---
title: Operating System Structures
chapter: 01-einfuehrung
lesson: 01-09-strukturen
order: 9
machine_translated: true
---
The structure of an operating system decisively determines its performance, flexibility, security, and maintainability. Over the course of the development of operating systems, various approaches have emerged, each with specific advantages and disadvantages. In this section, we will examine the most important operating system structures and compare their properties.

### Monolithic Systems

Monolithic systems represent the traditional approach to operating system architecture. In this structure, the entire operating system runs as "one program" in kernel mode. All functions of the operating system are closely intertwined and share a common address space. This leads to very efficient communication between the different parts of the system, since function calls can be made directly and without overhead. Technically, all parts of the kernel are linked into one program.

Early versions of Unix and the Linux kernel (although the modern Linux kernel can be viewed as a hybrid kernel) are examples of monolithic systems. The main advantage of this structure lies in its performance, since direct access to hardware resources and the tight integration of all components enable fast execution.

However, this structure also brings considerable disadvantages. The complexity and the diverse dependencies between the functions make monolithic systems hard to maintain and to extend. A fault in one part of the system can potentially bring the entire system down, which impairs stability and reliability.

:::quiz{src="01-09-strukturen.quiz.json"}:::