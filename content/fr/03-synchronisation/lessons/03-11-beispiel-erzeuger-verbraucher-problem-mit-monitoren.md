---
title: Exemple : problème du producteur/consommateur avec des moniteurs
chapter: 03-synchronisation
lesson: 03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren
order: 11
machine_translated: true
---
### Exemple : problème du producteur/consommateur avec des moniteurs

Voici un exemple d'implémentation du problème du producteur/consommateur avec des moniteurs en Java :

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

Dans cet exemple, les méthodes `put` et `take` sont synchronisées pour garantir l'exclusion mutuelle. Les appels à `wait()` bloquent le thread lorsque le tampon est plein (pour les producteurs) ou vide (pour les consommateurs). Les appels à `notifyAll()` informent les threads en attente des modifications de l'état du tampon.

:::quiz{src="03-11-beispiel-erzeuger-verbraucher-problem-mit-monitoren.quiz.json"}:::
