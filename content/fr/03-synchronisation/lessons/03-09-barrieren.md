---
title: Barrières
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
machine_translated: true
---
Les barrières sont des mécanismes de synchronisation développés spécialement pour la coordination de plusieurs threads ou processus travaillant en parallèle. Le concept de base d'une barrière consiste en ce qu'un nombre déterminé de threads s'arrêtent à un point donné de leur exécution et attendent que tous les threads concernés aient atteint ce point. Ce n'est qu'alors que tous les threads peuvent reprendre leur exécution simultanément.

La principale application des barrières se trouve dans les scénarios où plusieurs threads traitent une tâche par phases, chaque phase devant être achevée avant que la suivante ne puisse commencer. Un exemple typique est la simulation numérique parallèle, dans laquelle, à chaque pas de temps, tous les threads doivent terminer leurs calculs avant que le pas de temps suivant ne puisse commencer.

Dans la pratique, les barrières sont souvent utilisées dans le calcul scientifique, les algorithmes de tri parallèles et les systèmes répartis. Elles sont particulièrement utiles dans les situations où une reprise simultanée de tous les threads après un point de synchronisation est requise.

**Implémentation avec mutex/sémaphores**

L'implémentation d'une barrière à l'aide de mutex (Mutual Exclusion) et de variables de condition est une approche classique du traitement parallèle. Voici une implémentation possible en Java :

### Barrière réutilisable au moyen de sémaphores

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

Dans la pratique, on n'utiliserait pas cette implémentation Java, mais la classe `CyclicBarrier` de la bibliothèque standard Java.

Dans cette implémentation, un sémaphore binaire « mutex » est utilisé pour protéger la section critique dans laquelle la variable compteur `count` est mise à jour.

:::quiz{src="03-09-barrieren.quiz.json"}:::
