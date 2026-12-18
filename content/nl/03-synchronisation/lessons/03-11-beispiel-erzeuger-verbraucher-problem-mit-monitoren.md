---
title: 'Voorbeeld: producent-consumentprobleem met monitoren'
chapter: 03-synchronisation
lesson: 03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren
order: 11
machine_translated: true
---
### Voorbeeld: producent-consumentprobleem met monitoren

Hier is een voorbeeld voor de implementatie van het producent-consumentprobleem met monitoren in Java:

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

In dit voorbeeld zijn de methoden `put` en `take` gesynchroniseerd om de wederzijdse uitsluiting te waarborgen. De `wait()`-aanroepen blokkeren de thread wanneer de buffer vol (voor producenten) of leeg (voor consumenten) is. De `notifyAll()`-aanroepen brengen wachtende threads op de hoogte van wijzigingen in de buffertoestand.

:::quiz{src="03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren.quiz.json"}:::