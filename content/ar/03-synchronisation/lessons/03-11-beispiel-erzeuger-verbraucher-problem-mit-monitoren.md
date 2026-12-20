---
title: مثال: مشكلة المنتج المستهلك مع المراقبين
chapter: 03-synchronisation
lesson: 03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren
order: 11
machine_translated: true
---
### مثال: مشكلة المنتج المستهلك مع المراقبين

إليك مثالاً على تنفيذ مشكلة المنتج المستهلك (Erzeuger-Verbraucher) مع المراقبين بلغة Java:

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

في هذا المثال، الدالتان `put` و`take` مزمنتان لضمان الإقصاء المتبادل. وتعلّق استدعاءات `wait()` الخيط عندما يكون المخزن المؤقت ممتلئاً (للمنتج) أو فارغاً (للمستهلك). وتُبلغ استدعاءات `notifyAll()` الخيوط المنتظرة عن التغييرات في حالة المخزن المؤقت.

:::quiz{src="03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren.quiz.json"}:::
