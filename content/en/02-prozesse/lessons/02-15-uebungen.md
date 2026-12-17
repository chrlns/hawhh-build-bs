---
title: Exercises and Tasks
machine_translated: true
chapter: 02-prozesse
lesson: 02-15-uebungen
order: 15
---
Tasks on the topic of processes:

1. What is the difference between a program and a process?
2. Name the three main states of a process.
3. What is a process control block (PCB) and what information does it contain?
4. Explain the difference between a thread and a process.
5. What is meant by "pseudo-parallelism" in processes?
6. Describe the typical process layout in main memory.
7. Explain how the `fork()` system call works in Unix/Linux.
8. What is the purpose of the `exec()` system call and why is fork() alone not sufficient for process creation?
9. What advantages do threads offer over processes?
10. Explain the difference between kernel-level threads and user-level threads.
11. Compare process creation in Unix/Linux with that in Windows.
12. Explain the concept of multilevel feedback queueing in scheduling.
13. Describe how the round-robin scheduling algorithm works and discuss its pros and cons.
14. How does priority-based scheduling in Windows work? Explain the various priority classes.
15. Explain the concept of gang scheduling in multiprocessor systems.
16. Implement a program in Java that creates several threads and coordinates their execution. Use the methods `sleep()`, `interrupt()`, and join().
17. Explain how the Completely Fair Scheduler (CFS) in Linux works. How is fairness between the processes ensured?
18. Compare the various scheduling algorithms (FCFS, SJF, SRTF, round-robin, priority-based) with regard to their suitability for different application scenarios (batch processing, interactive systems, real-time systems).
19. Design a scheduling method for a multiprocessor system that ensures both good load distribution and efficient use of cache contents.
20. Analyze the effects of different time slice sizes in round-robin scheduling on system performance. In doing so, consider the trade-off between response time and overhead through context switches.

:::quiz{src="02-15-uebungen.quiz.json"}:::