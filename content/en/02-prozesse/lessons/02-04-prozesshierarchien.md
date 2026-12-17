---
title: Process Hierarchies
machine_translated: true
chapter: 02-prozesse
lesson: 02-04-prozesshierarchien
order: 4
---
### Process Hierarchies

In Unix systems, processes form a hierarchical structure. Every process has a unique process ID (PID) and is, with the exception of the init process (PID 1 or 0), the child of another process. This parent-child relationship persists throughout the entire lifetime of the processes. The process hierarchy in Unix begins with the init process, which is started as the first process during system initialization. All other processes are direct or indirect descendants of this init process. This hierarchy enables a structured management of processes and supports concepts such as process groups.

But what happens to the child processes when a parent process terminates? This is not a problem: When a parent process terminates, its child processes are usually assigned to the init process.

### Process Termination

The termination of a process, also referred to as process termination, can occur for various reasons. In principle, a distinction is made between voluntary and involuntary termination. A voluntary termination occurs when a process has successfully completed its task or when it has recognized an error itself and then terminates. Involuntary termination can be triggered by the operating system due to serious errors (e. g. memory access violations) or by other processes by means of special system calls (such as `kill`[^fn1] in UNIX or `TerminateProcess`[^fn2] in Windows). When a process is terminated, all resources occupied by the process are freed, including main memory, open files, and I/O buffers. The operating system ensures that all child processes of the terminated process are either terminated or assigned to another process (typically the init process) in order to avoid orphaned processes.


[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess

:::quiz{src="02-04-prozesshierarchien.quiz.json"}:::