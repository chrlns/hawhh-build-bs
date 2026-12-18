---
title: Barriere
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
machine_translated: true
---
Le barriere sono meccanismi di sincronizzazione sviluppati appositamente per il coordinamento di più thread o processi che lavorano in parallelo. Il concetto fondamentale di una barriere consiste nel fatto che un numero stabilito di thread si fermi in un determinato punto della propria esecuzione e attenda, finché tutti i thread coinvolti non hanno raggiunto tale punto. Solo allora tutti i thread possono riprendere contemporaneamente la propria esecuzione.

La principale applicazione delle barriere si trova in scenari in cui più thread elaborano un compito in fasi, dove ogni fase deve essere completata prima che la successiva possa iniziare. Un esempio tipico è la simulazione numerica parallela, in cui a ogni passo di tempo tutti i thread devono completare i propri calcoli prima che possa iniziare il passo di tempo successivo.

Nella pratica, le barriere vengono spesso utilizzate nei calcoli scientifici, negli algoritmi di ordinamento paralleli e nei sistemi distribuiti. Esse sono particolarmente utili in situazioni in cui è richiesta la ripresa simultanea di tutti i thread dopo un punto di sincronizzazione.

**Implementazione con Mutex/Semaforo**

L'implementazione di una barriere utilizzando mutex (mutua esclusione) e variabili di condizione è un approccio classico nell'elaborazione parallela. Ecco una possibile implementazione in Java:

### Barriera riutilizzabile mediante semafori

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

Nella pratica non si userebbe questa implementazione Java, ma la classe `CyclicBarrier` della libreria standard di Java.

In questa implementazione viene utilizzato un semaforo binario «mutex» per proteggere la sezione critica in cui la variabile contatore `count` viene aggiornata.

:::quiz{src="03-09-barrieren.quiz.json"}:::