---
title: Barrieren
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
---
Barrieren sind Synchronisationsmechanismen, die speziell für die Koordination mehrerer parallel arbeitender Threads oder Prozesse entwickelt wurden. Das grundlegende Konzept einer Barriere besteht darin, dass eine festgelegte Anzahl von Threads an einem bestimmten Punkt ihrer Ausführung anhalten und warten, bis alle beteiligten Threads diesen Punkt erreicht haben. Erst dann dürfen alle Threads gleichzeitig ihre Ausführung fortsetzen.

Die Hauptanwendung von Barrieren findet sich in Szenarien, in denen mehrere Threads eine Aufgabe in Phasen bearbeiten, wobei jede Phase erst abgeschlossen sein muss, bevor die nächste beginnen kann. Ein typisches Beispiel hierfür ist die parallele numerische Simulation, bei der in jedem Zeitschritt alle Threads ihre Berechnungen abschließen müssen, bevor der nächste Zeitschritt beginnen kann.

In der Praxis werden Barrieren häufig in wissenschaftlichen Berechnungen, parallelen Sortieralgorithmen und verteilten Systemen eingesetzt. Sie sind besonders nützlich in Situationen, in denen eine gleichzeitige Fortsetzung aller Threads nach einem Synchronisationspunkt erforderlich ist.

**Implementierung mit Mutex/Semaphore**

Die Implementierung einer Barriere unter Verwendung von Mutex (Mutual Exclusion) und Bedingungsvariablen ist ein klassischer Ansatz in der Parallelverarbeitung. Hier ist eine mögliche Implementierung in Java:

### Wiederverwendbare Barriere mittels Semaphoren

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

In der Praxis würde man nicht diese Java-Implementierung verwenden, sondern die Klasse `CyclicBarrier` aus der Java-Standardbibliothek verwenden.

In dieser Implementierung wird ein binärer Semaphore „mutex" verwendet, um den kritischen Abschnitt zu schützen, in dem die Zählvariable `count` aktualisiert wird.

:::quiz{src="03-09-barrieren.quiz.json"}:::
