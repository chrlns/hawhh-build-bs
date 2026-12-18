---
title: Semáforos
chapter: 03-synchronisation
lesson: 03-07-semaphore
order: 7
machine_translated: true
---
Los semáforos son un concepto de sincronización de procesos introducido en 1965 por Edsger W. Dijkstra. Un semáforo es un mecanismo de bloqueo que bloquea o libera procesos bajo determinadas condiciones. La estructura básica de un semáforo consta de una variable contador entera $S \geq 0$, una cola de espera para procesos y dos funciones de acceso atómicas:

- P(S) («Passieren», pasar): Intenta obtener el permiso para pasar. Si S == 0, el proceso se encola en la cola de espera; de lo contrario, S se decrementa y el proceso puede entrar.
- V(S) («Verlassen», salir): Señala la salida de la sección crítica, incrementa S y despierta, en su caso, a un proceso en espera.

La implementación de los semáforos la realiza típicamente el sistema operativo, garantizándose la no interrumpibilidad de las operaciones mediante soporte de hardware (p. ej., con la instrucción «TestAndSet»).

### Semáforos generales

Los semáforos generales se inicializan con un valor n > 0 y pueden utilizarse para gestionar varios recursos. Las operaciones P(S) y V(S) se definen como sigue:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S--;

V(S): S++;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Los semáforos generales son especialmente adecuados para la gestión de búferes y para respetar condiciones de orden, como en el problema del «productor-consumidor».

### Semáforos binarios (mutex)

Un semáforo binario, denominado a veces mutex (mutual exclusion), es un caso particular del semáforo general en el que S solo puede tomar los valores 0 y 1. Se utiliza típicamente para la exclusión mutua al acceder a recursos compartidos. Las operaciones son similares a las de los semáforos generales, pero en la operación V se pone S directamente a 1:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S = 0;

V(S): S = 1;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Los mutex están frecuentemente implementados en lenguajes de programación o en bibliotecas de hilos como pthreads.

Aunque un mutex se considera un caso particular de semáforo, en bibliotecas como pthreads existe una diferencia decisiva en la práctica: los semáforos normalmente pueden ser utilizados por cualquier proceso sin restricciones. Cada proceso puede llamar a P o V. Un mutex, en cambio, normalmente solo puede ser liberado por el proceso que lo bloqueó.

:::quiz{src="03-07-semaphore.quiz.json"}:::