---
title: Esempio: problema produttore-consumatore con monitor
chapter: 03-synchronisation
lesson: 03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren
order: 11
machine_translated: true
---
### Esempio: problema produttore-consumatore con monitor

Ecco un esempio per l'implementazione del problema produttore-consumatore con monitor in Java:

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

In questo esempio i metodi `put` e `take` sono sincronizzati per garantire la mutua esclusione. Le chiamate a `wait()` bloccano il thread quando il buffer è pieno (per i produttori) o vuoto (per i consumatori). Le chiamate a `notifyAll()` informano i thread in attesa sulle modifiche allo stato del buffer.

:::quiz{src="03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren.quiz.json"}:::