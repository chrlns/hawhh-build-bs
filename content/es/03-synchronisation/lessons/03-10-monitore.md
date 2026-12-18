---
title: Monitores
chapter: 03-synchronisation
lesson: 03-10-monitore
order: 10
machine_translated: true
---
Los monitores son un concepto de sincronización introducido de forma independiente por Per Brinch Hansen (1973) y C.A.R. Hoare (1974). Un monitor encapsula en un módulo los datos compartidos y las operaciones que acceden a esos datos. El concepto básico de un monitor consiste en que en todo momento solo puede estar activo un hilo dentro del monitor, con lo que la exclusión mutua se garantiza automáticamente.

Las principales ventajas de los monitores son:

- Simplificación de la programación de la sincronización mediante el encapsulamiento de la lógica de sincronización
- Garantía automática de la exclusión mutua
- Mayor abstracción en comparación con mecanismos de sincronización de nivel más bajo como los semáforos

Además de los métodos sincronizados, los monitores ofrecen variables de condición, que permiten a los hilos esperar a que se cumplan ciertas condiciones y notificar a otros hilos cuando esas condiciones se satisfacen.

### Monitores en Java

En Java el concepto de monitor está integrado directamente en el lenguaje. Cada objeto Java posee implícitamente un monitor, que puede activarse mediante la palabra clave «synchronized». Los monitores se utilizan en Java de dos formas:

1. Métodos sincronizados: Al anteponer la palabra clave «synchronized» a la declaración de un método, todo el cuerpo del método (junto con todos los demás métodos sincronizados correspondientes de la clase) se convierte en una sección crítica.
2. Bloques sincronizados: Mediante el uso de un bloque «synchronized» dentro de un método se puede definir un fragmento de código concreto como zona crítica.

Ejemplo de un método sincronizado:

```java
public synchronized void criticalSection() {
    // Kritischer Abschnitt
}
```

Ejemplo de un bloque sincronizado:

```java
public void someMethod() {
    synchronized(this) {
        // Kritischer Abschnitt
    }
}
```

En la inmensa mayoría de los casos, por razones de rendimiento, se prefiere la segunda variante con bloques sincronizados.

### Exclusión mutua con monitores

En los monitores la exclusión mutua se aplica automáticamente. Cuando un hilo entra en un método o un bloque sincronizado, adquiere el bloqueo (lock) del monitor del objeto correspondiente. Los demás hilos que intenten entrar en métodos o bloques sincronizados del mismo objeto quedan bloqueados y se encolan en la cola de espera del monitor hasta que el primer hilo abandone el monitor.

### Condiciones de orden en monitores

Para escenarios de sincronización más complejos, en los que los hilos deben esperar a que se cumplan determinadas condiciones, los monitores de Java ofrecen los métodos `wait()`, `notify()` y `notifyAll()`. Estos métodos permiten a los hilos esperar dentro de un monitor y notificar a otros hilos:

- `wait()`: Un hilo libera el monitor y espera hasta que otro hilo lo notifica.
- `notify()`: Despierta a un único hilo en espera.
- `notifyAll()`: Despierta a todos los hilos en espera.

Estos métodos deben llamarse siempre dentro de un contexto sincronizado.

Además, el paquete `java.util.concurrent` ofrece mecanismos de sincronización avanzados como `ReentrantLock` y `Condition`, que permiten un control más fino de la sincronización.

:::quiz{src="03-10-monitore.quiz.json"}:::