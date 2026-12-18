---
title: Barreras
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
machine_translated: true
---
Las barreras son mecanismos de sincronización desarrollados específicamente para coordinar varios hilos o procesos que trabajan en paralelo. El concepto básico de una barrera consiste en que un número determinado de hilos se detiene en un punto concreto de su ejecución y espera hasta que todos los hilos implicados hayan alcanzado ese punto. Solo entonces los hilos pueden reanudar su ejecución al mismo tiempo.

La aplicación principal de las barreras se encuentra en escenarios en los que varios hilos resuelven una tarea por fases, donde cada fase debe completarse antes de que la siguiente pueda comenzar. Un ejemplo típico es la simulación numérica paralela, en la que en cada paso de tiempo todos los hilos deben terminar sus cálculos antes de que pueda empezar el siguiente paso.

En la práctica, las barreras se utilizan a menudo en cálculos científicos, algoritmos de ordenación paralelos y sistemas distribuidos. Son especialmente útiles en situaciones en las que se requiere que todos los hilos continúen simultáneamente tras un punto de sincronización.

**Implementación con mutex/semáforos**

La implementación de una barrera utilizando mutex (mutual exclusion) y variables de condición es un enfoque clásico en el procesamiento paralelo. Aquí hay una implementación posible en Java:

### Barrera reutilizable mediante semáforos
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

En la práctica no se usaría esta implementación en Java, sino la clase `CyclicBarrier` de la biblioteca estándar de Java.

En esta implementación se utiliza un semáforo binario «mutex» para proteger la sección crítica en la que se actualiza la variable contadora `count`.

:::quiz{src="03-09-barrieren.quiz.json"}:::
