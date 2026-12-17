---
title: Processes and Process Management
chapter: 01-einfuehrung
lesson: 01-08-prozesse-und-prozessmanagement
order: 8
machine_translated: true
---
### Processes and Process Management

Processes are units of execution in an operating system. A *process* is essentially an executable program loaded into memory. Every process has its own address space and can start further processes, which leads to a tree-like structure of processes.

*Process management* is one of the main tasks of the operating system. It includes the creation, scheduling, and termination of processes as well as the allocation of resources. Processes can communicate with the kernel via system calls and interact with one another through various inter-process communication (IPC) mechanisms.

An important aspect of process management is *scheduling*, in which it is decided which process receives CPU time when. Modern operating systems use complex scheduling algorithms in order to ensure a fair and efficient use of the CPU resources.

### File Systems

File systems are a central concept in operating systems. They organize and manage data on storage media in the form of files and directories. In Unix-like systems, the concept "everything is a file" is used, i.e. hardware components are also represented as a file (device file) and can in many cases be read from and written to as such.

File systems use a hierarchical structure in which files are organized in directories. Every process has a working directory within the directory tree of a file system. The working directory can be changed via system calls. File systems provide abstractions such as files and directories, independent of the underlying hardware, and implement access control and security mechanisms.

Modern operating systems often support several file system types, with many operating systems having their default file system. Windows uses NTFS, for example, Linux often ext4, and FreeBSD relies on the modern ZFS file system. Many file systems are structured similarly internally and use similar concepts such as journaling, in which write accesses are first written to a kind of log so that, in the event of a power failure, the integrity of the file system can be restored more quickly.

### System Calls

System calls (syscalls) are the interface between application programs and the operating system. They enable controlled access to system resources and form a critical security boundary between user mode and kernel mode.

Typical system calls include operations such as reading and writing files, creating and terminating processes, and managing memory. POSIX defines a standardized interface for system calls in Unix-like systems, while Windows provides the Win32 API as an interface to system functions.

:::info{title="System Calls"}
The implementation of system calls varies depending on the architecture. For example, on x86/amd64 CPUs, system calls are often triggered by special instructions such as `int 0x80` or `syscall`. These mechanisms enable the secure transition from user mode into kernel mode, where the actual system function is executed.
:::

:::quiz{src="01-08-prozesse-und-prozessmanagement.quiz.json"}:::