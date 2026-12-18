---
title: Implementación de procesos e hilos
chapter: 02-prozesse
lesson: 02-07-implementierung
order: 7
machine_translated: true
---
### Implementación en Unix/Linux

En los sistemas Unix/Linux, la implementación de procesos e hilos se basa en un concepto unificado denominado «tarea» (task). Cada tarea, sea un proceso o un hilo, se identifica mediante un ID de tarea único. Esta arquitectura permite al núcleo tratar procesos e hilos de manera prácticamente idéntica, lo que sin duda es eficiente.

La creación de procesos en Unix/Linux se realiza tradicionalmente mediante la llamada al sistema `fork()`. Esta llamada crea una copia exacta del proceso que la invoca, y el nuevo proceso se denomina proceso hijo. La llamada `fork()` retorna dos veces: una en el proceso padre y otra en el proceso hijo recién creado. Para ejecutar código distinto en el proceso padre y en el hijo, se comprueba el valor de retorno de `fork()`: si es 0, nos encontramos en el proceso hijo.

Para la implementación de hilos, Linux ofrece una variante especial de la llamada al sistema `fork()`: `clone()`[^fn1]. La llamada al sistema `clone()` ofrece la posibilidad de determinar con precisión, mediante parámetros, la porción del contexto y del espacio de direcciones de proceso que se comparte. Esto permite un control granular sobre qué recursos deben compartirse entre el proceso padre y la tarea recién creada.

Las primeras implementaciones de fork eran ineficientes, porque en la práctica se copiaba la memoria del proceso padre. Hoy en día esto ya no ocurre, ya que gracias a la memoria virtual es posible compartir la memoria con el proceso padre hasta que se produce un acceso de escritura (copy on write). Si después de fork sigue una llamada al sistema exec, esta copia innecesaria desaparece. Además, en la API POSIX existe también una llamada al sistema posix_spawn, que simplifica la creación de un proceso completamente nuevo.

### Implementación en Windows

A diferencia de Unix/Linux, Windows sigue otro enfoque en la implementación de procesos e hilos. Windows ofrece un soporte completo y nativo para los hilos, que se consideran las unidades de ejecución básicas. Los procesos en Windows sirven principalmente como contenedores de recursos, mientras que los hilos representan las verdaderas unidades ejecutables.

La creación de procesos en Windows se realiza mediante la llamada al sistema `CreateProcess()`. Esta llamada es más compleja que la `fork()` de Unix y combina las funcionalidades de `fork()` y `exec()` en una única llamada. `CreateProcess()` crea un nuevo proceso y, al mismo tiempo, carga el código del programa en el espacio de direcciones del nuevo proceso. La llamada devuelve un «handle» al nuevo proceso, que sirve como referencia de objeto para operaciones posteriores.

Los hilos se crean en Windows mediante la llamada a la API `CreateThread()`. Cada hilo en Windows es un hilo de nivel de núcleo (kernel-level thread), lo que significa que la planificación la realiza directamente el núcleo del sistema operativo. Windows ofrece una serie de funciones de API para la gestión de hilos, entre ellas `GetCurrentThread()`, `SuspendThread()`, `ResumeThread()`, `Sleep()` y `CloseHandle()`.

Una diferencia importante con Unix/Linux es que Windows no mantiene automáticamente una relación padre-hijo entre los procesos después de la creación. En su lugar, Windows ofrece la posibilidad de agrupar procesos mediante lo que se denomina objetos de trabajo (job objects) (llamada al sistema `CreateJobObject()`), lo que permite la gestión conjunta de procesos.

[^fn1]: https://man7.org/linux/man-pages/man2/clone.2.html

:::quiz{src="02-07-implementierung.quiz.json"}:::
