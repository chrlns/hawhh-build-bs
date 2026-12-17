---
title: Beispiel: Erzeuger-Verbraucher-Problem mit Monitoren
chapter: 03-synchronisation
lesson: 03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren
order: 11
---
### Beispiel: Erzeuger-Verbraucher-Problem mit Monitoren

Hier ist ein Beispiel für die Implementierung des Erzeuger-Verbraucher-Problems mit Monitoren in Java:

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

In diesem Beispiel sind die Methoden `put` und `take` synchronisiert, um den wechselseitigen Ausschluss zu gewährleisten. Die `wait()`-Aufrufe blockieren den Thread, wenn der Puffer voll (für Erzeuger) oder leer (für Verbraucher) ist. Die `notifyAll()`-Aufrufe informieren wartende Threads über Änderungen im Pufferzustand.

:::quiz{src="03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren.quiz.json"}:::
