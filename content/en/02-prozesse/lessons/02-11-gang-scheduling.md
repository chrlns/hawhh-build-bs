---
title: Gang Scheduling
machine_translated: true
chapter: 02-prozesse
lesson: 02-11-gang-scheduling
order: 11
---
### Gang Scheduling

Gang scheduling is a technique that was developed specifically for optimizing threads that frequently communicate with each other. With this method, threads belonging together are considered as a group ("gang") and scheduled together.

The main goal of gang scheduling is to have all members of a group running simultaneously on different CPUs, provided that enough CPUs are available. This means that all threads on all involved CPUs start and end their time slices synchronously.

The great advantage of this approach lies in the reduction of waiting times in inter-thread communication. Since all threads of a group are active at the same time, they do not have to wait for other threads of their group to receive CPU time. This can considerably increase the efficiency of applications that rely heavily on thread communication.

Gang scheduling can be particularly useful in environments with intensive parallel processing, such as scientific computing or certain database operations. From the perspective of cache efficiency, this method can be suboptimal if the processes do not have a (large) common cache and shared data of the threads has to be kept synchronized in different processor caches.

:::quiz{src="02-11-gang-scheduling.quiz.json"}:::