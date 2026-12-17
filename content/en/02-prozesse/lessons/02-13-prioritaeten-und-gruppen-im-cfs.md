---
title: Priorities and Groups in the CFS
machine_translated: true
chapter: 02-prozesse
lesson: 02-13-prioritaeten-und-gruppen-im-cfs
order: 13
---
### Priorities and Groups in the CFS

The CFS also takes priorities into account and implements a grouping concept to ensure a fair resource distribution.

Priorities are implemented in the CFS through a weighting of the virtual runtime. The formula for updating the virtual runtime (`vruntime`) is:

$$ \texttt{vruntime } += t \cdot ( \text{ Gewichtung basierend auf nice-Wert}) $$

Here, a low nice value (higher priority) leads to a slower increase of the vruntime, while a high nice value (lower priority) leads to a faster increase. This causes tasks with low priority to move to the right in the red-black tree faster and thus to be selected less often.

The concept of task groups enables the CFS to ensure fairness not only between individual tasks, but also between groups of tasks. Each group receives a common vruntime value, which is used for the scheduling decisions between groups. Within a group, the CFS algorithm is then applied again to divide the computing time fairly among the group members.

A remarkable property of the CFS is its friendliness toward I/O-heavy processes. Since such processes often block and consume less CPU time, they tend to stay on the left in the red-black tree and are preferentially selected when they are ready to run. This leads to a good responsiveness of the system with I/O-intensive workloads.

:::quiz{src="02-13-prioritaeten-und-gruppen-im-cfs.quiz.json"}:::