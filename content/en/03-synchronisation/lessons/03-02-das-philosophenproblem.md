---
title: The Dining Philosophers Problem
chapter: 03-synchronisation
lesson: 03-02-das-philosophenproblem
order: 2
machine_translated: true
---
### The Dining Philosophers Problem

The dining philosophers problem, first formulated by Edsger Dijkstra, is a classic example of synchronization problems in computer science. It illustrates the challenges of resource allocation and of avoiding deadlocks.

The problem describes a situation in which $n$ philosophers sit at a round table. Each philosopher has a plate of spaghetti in front of them and a fork between themselves and their neighbor. To be able to eat, a philosopher needs two forks. The philosophers alternate between thinking and eating, whereby to eat they must pick up both neighboring forks.

The challenge consists in developing an algorithm that allows all philosophers to eat alternately without problems arising (e.g. if all of them simultaneously pick up the right fork and wait for the left one) or individual philosophers starving (i.e. never getting the chance to eat).

*[in progress]*

### Requirements for Solutions to Mutual Exclusion

Effective solutions for mutual exclusion must satisfy the following criteria:

1. *Mutual Exclusion*: At no point in time may more than one process be inside the critical section.
2. *Progress*: Processes outside the critical section must not prevent other processes from entering the critical section.
3. *Bounded Waiting*: No process may have to wait infinitely long for permission to enter the critical section.
4. *Performance*: The solution should not excessively impair system performance.
5. *Fairness*: All processes should have equal chances of entering the critical section.
6. *Scalability*: The solution should function efficiently even with a large number of processes.