---
title: Gestión y planificación de hilos
chapter: 02-prozesse
lesson: 02-06-threadverwaltung-und-scheduling
order: 6
machine_translated: true
---
### Gestión y planificación de hilos

La gestión y la planificación de los hilos pueden realizarse en dos niveles fundamentales: a nivel de sistema operativo (Kernel-Level-Threads) o a nivel de aplicación (User-Level-Threads). Con los Kernel-Level-Threads, el sistema operativo asume la gestión completa. Este es el caso normal en los sistemas operativos modernos. Esto permite al sistema operativo planificar y gestionar los hilos directamente, lo cual es útil cuando un hilo se bloquea, ya que otro hilo del mismo proceso puede usar la CPU de inmediato.

Los User-Level-Threads, por el contrario, son gestionados por el propio proceso de aplicación, sin que el núcleo tenga conocimiento de ellos. Esto puede ser útil en sistemas que no ofrecen soporte nativo de hilos, pero tiene el inconveniente de que un hilo que se bloquee puede bloquear todo el proceso.

La planificación de hilos sigue principios similares a los de la planificación de procesos, con algoritmos como Round-Robin o la planificación basada en prioridades. En sistemas multiprocesador se emplean técnicas especiales como la planificación *gang* (gang scheduling), en la que los hilos que pertenecen juntos se ejecutan como un grupo en distintas CPUs al mismo tiempo. De este modo se evita que los procesos con muchos hilos reciban más recursos que los procesos con un solo hilo.

### Problemas del multihilo

*[en progreso]*

### Hilos en Java

El lenguaje de programación Java ofrece soporte integrado para hilos. Los conceptos principales de la programación con hilos en Java incluyen:

- La clase `Thread` y la interfaz `Runnable`
- Métodos para la creación, el control y la sincronización de hilos
- La palabra clave `synchronized` para la seguridad entre hilos

Existen otros conceptos de multihilo (por ejemplo, los pools de hilos) y mecanismos de sincronización en Java, que dejamos fuera en este punto.

Un hilo de Java se puede crear extendiendo la clase `Thread` o implementando la interfaz `Runnable`. El método `run()` define el código que se ejecuta en el hilo. Los hilos se inician con el método `start()`, que internamente llama al método `run()`. Tipicamente, los hilos de Java se mapean sobre hilos del sistema operativo, aunque no es obligatorio. Es posible (y las JVM para sistemas empotrados también lo hacen) implementar los hilos de Java como User-Level-Threads («hilos verdes»).

### Hilos POSIX

Los hilos POSIX, a menudo denominados `pthreads`, son una interfaz de programación estándar en C para la creación y la gestión de hilos en C/C++ y en lenguajes de programación compatibles con ellos. Ofrecen una API multiplataforma para la programación con hilos en sistemas operativos similares a Unix. Entre las funciones importantes de la API de pthreads se encuentran:

- `pthread_create()` para crear nuevos hilos
- `pthread_join()` para esperar a la finalización de un hilo
- `pthread_mutex_lock()` y `pthread_mutex_unlock()` para la sincronización de hilos
