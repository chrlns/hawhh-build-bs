---
title: Exemplo: problema do produtor-consumidor com monitores
chapter: 03-synchronisation
lesson: 03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren
order: 11
machine_translated: true
---
### Exemplo: problema do produtor-consumidor com monitores

Eis um exemplo de implementação do problema do produtor-consumidor com monitores em Java:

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

Neste exemplo, os métodos `put` e `take` são sincronizados para garantir a exclusão mútua. As chamadas `wait()` bloqueiam o thread quando o buffer está cheio (para os produtores) ou vazio (para os consumidores). As chamadas `notifyAll()` informam os threads em espera sobre alterações no estado do buffer.

:::quiz{src="03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren.quiz.json"}:::