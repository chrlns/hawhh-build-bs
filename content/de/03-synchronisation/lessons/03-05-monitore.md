---
title: Monitore
chapter: 03-synchronisation
lesson: 03-05-monitore
order: 5
---
Monitore sind ein Synchronisationskonzept, das 1974 von C.A.R. Hoare und Per Brinch Hansen eingeführt wurde. Ein Monitor kapselt gemeinsam genutzte Daten und die Operationen, die auf diese Daten zugreifen, in einem Modul. Das grundlegende Konzept eines Monitors besteht darin, dass zu jedem Zeitpunkt nur ein Thread innerhalb des Monitors aktiv sein kann, wodurch der wechselseitige Ausschluss automatisch gewährleistet wird.

Die Hauptvorteile von Monitoren sind:

- Vereinfachung der Synchronisationsprogrammierung durch Kapselung der Synchronisationslogik
- Automatische Gewährleistung des wechselseitigen Ausschlusses
- Höhere Abstraktion im Vergleich zu niedrigeren Synchronisationsmechanismen wie Semaphoren

Monitore bieten zusätzlich zu den synchronisierten Methoden auch Bedingungsvariablen, die es Threads ermöglichen, auf bestimmte Bedingungen zu warten und andere Threads zu benachrichtigen, wenn diese Bedingungen erfüllt sind.

### Monitore in Java

In Java ist das Monitor-Konzept direkt in die Sprache integriert. Jedes Java-Objekt besitzt implizit einen Monitor, der durch das Schlüsselwort „synchronized" aktiviert werden kann. Die Verwendung von Monitoren in Java erfolgt auf zwei Arten:

1. Synchronisierte Methoden: Durch Voranstellen des Schlüsselworts „synchronized" vor eine Methodendeklaration wird der gesamte Methodenrumpf (zusammen mit allen anderen entsprechenden synchronisierten Methoden der Klasse) zu einem kritischen Abschnitt.
2. Synchronisierte Blöcke: Durch Verwendung des „synchronized"-Blocks innerhalb einer Methode kann ein bestimmter Codeabschnitt als kritischer Bereich definiert werden.

Beispiel für eine synchronisierte Methode:

```java
public synchronized void criticalSection() {
    // Kritischer Abschnitt
}
```

Beispiel für einen synchronisierten Block:

```java
public void someMethod() {
    synchronized(this) {
        // Kritischer Abschnitt
    }
}
```

In den allermeisten Fällen ist aus Performancegründen die zweite Variante mit synchronisierten Blöcken zu bevorzugen.

### Wechselseitiger Ausschluss mit Monitoren

Der wechselseitige Ausschluss wird in Monitoren automatisch durchgesetzt. Wenn ein Thread eine synchronisierte Methode oder einen synchronisierten Block betritt, erwirbt er den Monitor-Lock des entsprechenden Objekts. Andere Threads, die versuchen, synchronisierte Methoden oder Blöcke desselben Objekts zu betreten, werden blockiert und in die Monitor-Warteschlange eingereiht, bis der erste Thread den Monitor verlässt.

### Reihenfolgebedingungen in Monitoren

Für komplexere Synchronisationsszenarien, bei denen Threads auf bestimmte Bedingungen warten müssen, bieten Monitore in Java die Methoden `wait()`, `notify()` und `notifyAll()`. Diese Methoden ermöglichen es Threads, innerhalb eines Monitors zu warten und andere Threads zu benachrichtigen:

- `wait()`: Ein Thread gibt den Monitor frei und wartet, bis er von einem anderen Thread benachrichtigt wird.
- `notify()`: Weckt einen einzelnen wartenden Thread auf.
- `notifyAll()`: Weckt alle wartenden Threads auf.

Diese Methoden müssen immer innerhalb eines synchronisierten Kontexts aufgerufen werden.

Zusätzlich bietet das `java.util.concurrent`-Paket erweiterte Synchronisationsmechanismen wie `ReentrantLock` und `Condition`, die eine feinere Kontrolle über die Synchronisation ermöglichen.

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