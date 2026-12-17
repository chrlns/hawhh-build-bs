---
title: Implementation in Unix and Windows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
machine_translated: true
---
### Implementation in Unix and Windows

The implementation of virtual memory varies between different operating systems; here, by way of example, the differences between Unix and Windows, which each pursue different approaches.

In Unix-based systems:

- Use of a global replacement strategy
- Use of a "page daemon" that periodically checks the memory state and swaps out pages when needed
- Use of a modified clock algorithm for page replacement
- Implementation of a "swapper" process that swaps whole processes in and out in order to regulate memory pressure

In Windows:

- Use of a local replacement strategy based on the *working set* model
- Each process has a minimal and a maximal working set
- Use of a "balance set manager" that periodically checks the system state
- Implementation of a "working set manager" that adjusts the size of the processes' working sets
- Combination of working set and page fault frequency strategies for adaptive memory allocation

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::