---
title: Example: Producer-Consumer Problem with Monitors
chapter: 03-synchronisation
lesson: 03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren
order: 11
machine_translated: true
---
### Example: Producer-Consumer Problem with Monitors

Here is an example of implementing the producer-consumer problem with monitors in Java:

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

In this example, the `put` and `take` methods are synchronized to ensure mutual exclusion. The `wait()` calls block the thread when the buffer is full (for producers) or empty (for consumers). The `notifyAll()` calls inform waiting threads about changes in the buffer state.

:::quiz{src="03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren.quiz.json"}:::