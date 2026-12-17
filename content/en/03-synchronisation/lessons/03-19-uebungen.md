---
title: Exercises and Tasks
chapter: 03-synchronisation
lesson: 03-19-uebungen
order: 19
machine_translated: true
---
Exercises and tasks on the topic of synchronization:

1. What is meant by a critical section?
2. Name the six criteria that solutions for mutual exclusion must fulfill.
3. Explain the difference between a semaphore and a mutex.
4. What are the basic operations of a semaphore?

5. Explain the concept of spinlocks and discuss their advantages and disadvantages.
6. Describe how the TestAndSet instruction works and its significance for synchronization.
7. How does a monitor work, and what advantages does it offer over semaphores?
8. Explain the difference between blocking and non-blocking send in message passing.
9. What is the difference between direct and indirect addressing in message passing?

10. Implement a solution for the producer-consumer problem with semaphores in pseudocode.
11. Explain how barriers work and implement a barrier with a mutex in pseudocode.
12. Compare the synchronization mechanisms in UNIX and Windows. What similarities and differences are there?
13. Explain the four necessary conditions for a deadlock and give an example for each condition.
14. Describe the banker's algorithm for deadlock avoidance and discuss its practical applicability.

15. Design a solution for the dining philosophers problem using monitors in Java. Explain how your solution prevents deadlocks.
16. Implement your own semaphore class in Java using lower-level synchronization primitives (e.g. `wait()` and `notify()`).
17. Compare the various strategies for deadlock handling (prevention, avoidance, detection, and recovery) in terms of their advantages and disadvantages in real systems.
18. Design a protocol for distributed synchronization in a network of computers that avoids deadlocks and efficiently deals with network latency and failures.
19. Analyze the impact of different synchronization mechanisms on the performance and scalability of multicore systems. Propose optimizations for common synchronization scenarios.

:::quiz{src="03-19-uebungen.quiz.json"}:::