---
title: Bariery
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
machine_translated: true
---
Bariery są mechanizmami synchronizacji, które zostały specjalnie opracowane do koordynacji kilku równolegle pracujących wątków lub procesów. Podstawowa koncepcja bariery polega na tym, że określona liczba wątków zatrzymuje się w konkretnym punkcie swojego wykonania i czeka, aż wszystkie uczestniczące wątki osiągną ten punkt. Dopiero wtedy wszystkie wątki mogą jednocześnie kontynuować swoje wykonanie.

Główne zastosowanie barier znajdujemy w scenariuszach, w których kilka wątków przetwarza zadanie w fazach, przy czym każda faza musi zostać zakończona, zanim będzie można rozpocząć następną. Typowym przykładem jest tu równoległa symulacja numeryczna, w której w każdym kroku czasowym wszystkie wątki muszą zakończyć swoje obliczenia, zanim będzie można rozpocząć następny krok czasowy.

W praktyce bariery są często stosowane w obliczeniach naukowych, równoległych algorytmach sortowania i systemach rozproszonych. Są szczególnie przydatne w sytuacjach, w których konieczne jest jednoczesne kontynuowanie wszystkich wątków po punkcie synchronizacji.

**Implementacja z mutex/semafor**

Implementacja bariery z wykorzystaniem mutexa (mutual exclusion) i zmiennych warunkowych jest klasycznym podejściem w przetwarzaniu równoległym. Oto możliwa implementacja w Java:

### Wielokrotnego użytku bariera za pomocą semaforów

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

W praktyce nie używałbyś tej implementacji Java, lecz klasę `CyclicBarrier` z biblioteki standardowej Java.

W tej implementacji używa się binarnego semafora »mutex«, aby chronić sekcję krytyczną, w której aktualizowana jest zmienna zliczająca `count`.

:::quiz{src="03-09-barrieren.quiz.json"}:::
