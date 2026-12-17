---
title: Barriers
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
machine_translated: true
---
Barriers are synchronization mechanisms that were developed specifically for coordinating multiple threads or processes working in parallel. The basic concept of a barrier is that a fixed number of threads stop at a certain point in their execution and wait until all participating threads have reached this point. Only then are all threads allowed to resume their execution simultaneously.

The main application of barriers is found in scenarios in which multiple threads process a task in phases, where each phase must be completed before the next one can begin. A typical example of this is parallel numerical simulation, in which all threads must finish their calculations in each time step before the next time step can begin.

In practice, barriers are frequently used in scientific computing, parallel sorting algorithms, and distributed systems. They are especially useful in situations where the simultaneous continuation of all threads after a synchronization point is required.

**Implementation with Mutex/Semaphore**

The implementation of a barrier using a mutex (mutual exclusion) and condition variables is a classic approach in parallel processing. Here is a possible implementation in Java:

### Reusable Barrier Using Semaphores

```java
import java.util.concurrent.Semaphore;
	
public class Barrier {
	
	private final int p;    // Gesamtanzahl der Threads
	private int count = 0;  // Threads in der aktuellen Phase
	private final Semaphore mutex = new Semaphore(1);
	private final Semaphore gate = new Semaphore(0);
	
	public Barrier(int p) {
		this.p = p;
	}
	
	public void barrier() throws InterruptedException {
		mutex.acquire();
		count++;
		if (count == p) {
			gate.release(p);
		}
		mutex.release();
		
		gate.acquire(); // Alle Threads warten hier
		
		mutex.acquire();
		count--;
		mutex.release();
	}
}
```

In practice, one would not use this Java implementation, but rather use the `CyclicBarrier` class from the Java standard library.

In this implementation, a binary semaphore "mutex" is used to protect the critical section in which the counter variable `count` is updated.

:::quiz{src="03-09-barrieren.quiz.json"}:::