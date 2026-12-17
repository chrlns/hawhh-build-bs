---
title: Strategies against Deadlocks
chapter: 03-synchronisation
lesson: 03-18-strategien-gegen-deadlocks
order: 18
machine_translated: true
---
### Strategies against Deadlocks

There are four main strategies for dealing with deadlocks.

#### Deadlock Prevention

This strategy aims to make at least one of the four necessary conditions for deadlocks structurally impossible:

- **Abolishing mutual exclusion:** This is often not possible, since many resources require exclusive access.
- **Preventing "Hold and Wait":** Processes must request all required resources at once. This can lead to inefficient use of resources.
- **Introducing preemption:** Resources can be forcibly taken away from processes. This is not practical for many resource types.
- **Avoiding circular wait:** Resources are requested in a fixed order. This can restrict the flexibility of the system, but it is often the only practical option when programming.

#### Deadlock Avoidance

With this strategy, the system is monitored continuously to ensure that it never enters an unsafe state that could lead to a deadlock. A well-known algorithm for this is Dijkstra's banker's algorithm:

- The algorithm checks with each resource request whether the allocation would lead to an unsafe state.
- A state is considered safe if there is an order in which all processes can have their maximum resource requests fulfilled and terminate.
- Resources are only allocated if the resulting state is safe.

The banker's algorithm, however, requires advance knowledge of the maximum resource requests of all processes, which is often not available in practice.

#### Deadlock Detection and Recovery

This strategy allows deadlocks to occur but tries to detect and resolve them:

- **Detection:** The system is analyzed periodically or when a deadlock is suspected, often with the help of resource allocation graphs or variants of the banker's algorithm.
- **Recovery:** After a deadlock has been detected, various measures can be taken:
  - Terminating one or more involved processes
  - Forcible preemption of resources
  - Rolling back processes to an earlier, safe state

#### Operating System Heuristics

In practice, many operating systems use heuristic approaches to avoid deadlocks or minimize their impact:

- Time limits for resource allocations
- Prioritization of processes
- Use of resource managers (e.g. spooling for printers)
- Regularly checking and terminating long-blocked processes

These heuristics offer no guarantee against deadlocks, but they can be effective in many practical scenarios.

In summary, it can be said that the choice of deadlock strategy depends on the specific requirements and properties of the system. While deadlock prevention and avoidance may be preferred in safety-critical systems, heuristic approaches are often more practical in many general applications due to their flexibility and lower overhead.

:::quiz{src="03-18-strategien-gegen-deadlocks.quiz.json"}:::