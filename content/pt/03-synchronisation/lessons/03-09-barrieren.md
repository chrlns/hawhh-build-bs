---
title: Barreiras
chapter: 03-synchronisation
lesson: 03-09-barrieren
order: 9
machine_translated: true
---
As barreiras são mecanismos de sincronização desenvolvidos especificamente para a coordenação de vários threads ou processos que trabalham em paralelo. O conceito básico de uma barreira é que um número definido de threads interrompa sua execução em um ponto específico e aguarde até que todas as threads envolvidas tenham chegado a esse ponto. Somente então todas as threads podem retomar sua execução simultaneamente.

A principal aplicação de barreiras encontra-se em cenários em que várias threads processam uma tarefa em fases, devendo cada fase ser concluída antes que a próxima possa começar. Um exemplo típico é a simulação numérica paralela, na qual, em cada passo de tempo, todas as threads devem concluir seus cálculos antes que o próximo passo de tempo possa começar.

Na prática, as barreiras são frequentemente usadas em cálculos científicos, algoritmos de ordenação paralela e sistemas distribuídos. Elas são especialmente úteis em situações em que é necessária a retomada simultânea de todas as threads após um ponto de sincronização.

**Implementação com mutex/semáforo**

A implementação de uma barreira usando mutex (mutual exclusion) e variáveis de condição é uma abordagem clássica no processamento paralelo. Eis uma implementação possível em Java:

### Barreira reutilizável por meio de semáforos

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

Na prática, não se usaria essa implementação em Java, mas sim a classe `CyclicBarrier` da biblioteca padrão do Java.

Nessa implementação, um semáforo binário «mutex» é usado para proteger a seção crítica em que a variável de contagem `count` é atualizada.

:::quiz{src="03-09-barrieren.quiz.json"}:::