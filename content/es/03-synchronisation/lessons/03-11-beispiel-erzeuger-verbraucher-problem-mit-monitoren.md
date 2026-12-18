---
title: Ejemplo: problema del productor-consumidor con monitores
chapter: 03-synchronisation
lesson: 03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren
order: 11
machine_translated: true
---
### Ejemplo: problema del productor-consumidor con monitores

Aquí hay un ejemplo de la implementación del problema del productor-consumidor con monitores en Java:

```java
public class BoundedBuffer<E> {
    private final E[] buffer;
    private int count, in, out;
    
    @SuppressWarnings("unchecked")
    public BoundedBuffer(int size) {
        buffer = (E[]) new Object[size];
        count = in = out = 0;
    }
    
    public synchronized void put(E item) throws InterruptedException {
        while (count == buffer.length) {
            wait();
        }
        buffer[in] = item;
        in = (in + 1) % buffer.length;
        count++;
        notifyAll();
    }
    
    public synchronized E take() throws InterruptedException {
        while (count == 0) {
            wait();
        }
        E item = buffer[out];
        out = (out + 1) % buffer.length;
        count--;
        notifyAll();
        return item;
    }
}
```

En este ejemplo, los métodos `put` y `take` están sincronizados para garantizar la exclusión mutua. Las llamadas a `wait()` bloquean el hilo cuando el búfer está lleno (para los productores) o vacío (para los consumidores). Las llamadas a `notifyAll()` informan a los hilos en espera de los cambios en el estado del búfer.

:::quiz{src="03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren.quiz.json"}:::