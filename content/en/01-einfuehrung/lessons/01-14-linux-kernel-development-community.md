---
title: Linux Kernel Development Community
chapter: 01-einfuehrung
lesson: 01-14-linux-kernel-development-community
order: 14
machine_translated: true
---
### Linux Kernel Development Community

One of the most remarkable aspects of Linux at the time is its development community. The open development process of the Linux kernel is a prime example of successful open-source development and distributed collaboration and has, overall, inspired the open-source community. The version control system Git also originally emerged for the development of the Linux kernel (Linus Torvalds had his fingers in the pie here as well).

The current Linux sources are available at [https://www.kernel.org](https://www.kernel.org), and the communication of the community runs mainly over the Linux Kernel Mailing List (lkml). The codebase is divided into subsystems, with each subsystem having its own maintainer. This structure is organized hierarchically, with Linus Torvalds at the top as the ultimate decision-making instance for changes to the kernel.

This combination of technical capability and community development makes Linux an interesting object of study for anyone who deals with operating systems. It embodies many of the principles and concepts that we will discuss here, and at the same time it offers practical insights into the challenges and solutions of modern operating system development. For us, reason enough to draw on Linux again and again as a practical example in the course of the document.

:::info{title="Which Programming Language?"}
The question of which programming language operating system kernels are created in can be answered quite quickly: almost always C, with a bit of assembler.

There are experimental operating systems that try, for example, to integrate Java into the kernel, but their practical suitability is questionable here. More interesting are approaches that use the comparatively new programming language Rust, which is fairly well compatible with C modules. Linus Torvalds has announced that he will accept Rust code in the Linux kernel.
It may be assumed that Rust will in the long run replace the language C as the main language for systems development.
:::

:::quiz{src="01-14-linux-kernel-development-community.quiz.json"}:::