---
title: Barrières
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
machine_translated: true
---
Barrières zijn synchronisatiemechanismen die speciaal zijn ontwikkeld voor de coördinatie van meerdere parallel werkende threads of processen. Het basisconcept van een barrière bestaat erin dat een vast aantal threads op een bepaald punt van hun uitvoering stopt en wacht tot alle betrokken threads dat punt hebben bereikt. Pas dan mogen alle threads gelijktijdig hun uitvoering voortzetten.

De hoofdtoepassing van barrières vindt men in scenario's waarin meerdere threads een opdracht in fasen verwerken, waarbij elke fase eerst afgerond moet zijn voordat de volgende kan beginnen. Een typisch voorbeeld hiervoor is de parallelle numerieke simulatie, waarbij bij elke tijdstap alle threads hun berekeningen moeten voltooien voordat de volgende tijdstap kan beginnen.

In de praktijk worden barrières vaak ingezet in wetenschappelijke berekeningen, parallelle sorteer-algoritmen en verdeelde systemen. Ze zijn bijzonder nuttig in situaties waarin een gelijktijdige voortzetting van alle threads na een synchronisatiepunt vereist is.

**Implementatie met mutex/semaphore**

De implementatie van een barrière met behulp van mutex (Mutual Exclusion) en conditionele variabelen is een klassieke aanpak in de parallelverwerking. Hier is een mogelijke implementatie in Java:

### Herbruikbare barrière via semaphores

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

In de praktijk zou men deze Java-implementatie niet gebruiken, maar de klasse `CyclicBarrier` uit de Java-standaardbibliotheek gebruiken.

In deze implementatie wordt een binaire semaphore «mutex» gebruikt om de kritieke sectie te beschermen waarin de telvariabele `count` wordt bijgewerkt.

:::quiz{src="03-09-barrieren.quiz.json"}:::