---
title: Mecanismos de sincronización POSIX
chapter: 03-synchronisation
lesson: 03-13-posix-synchronisation
order: 13
machine_translated: true
---
### Señales

Las señales son un mecanismo en los sistemas UNIX para la comunicación entre procesos y el control de procesos. Permiten informar a los procesos de los sucesos ocurridos y reaccionar a ellos. Las características principales de las señales en UNIX son:

- Las señales son interrupciones de software que pueden enviarse de forma asíncrona a los procesos.
- Pueden enviarse de un proceso a otro o internamente desde el núcleo del sistema operativo.
- Los procesos pueden definir controladores de señales (signal handlers) para reaccionar a señales específicas.
- El envío y la recepción de señales son gestionados por el núcleo del sistema operativo.

Un aspecto importante de las señales es que las señales que ocurren simultáneamente se presentan al proceso en un orden impredecible. Esto puede plantear dificultades en la programación, en particular cuando el orden del procesamiento de señales es crítico.

Las señales se emplean a menudo con diversos fines, como por ejemplo:

- Control de procesos (p. ej., SIGKILL para terminar un proceso)
- Tratamiento de errores (p. ej., SIGSEGV en errores de acceso a memoria)
- Comunicación entre procesos
- Eventos temporizados (p. ej., SIGALRM para temporizadores)

El uso de señales requiere una programación cuidadosa, ya que puede provocar race conditions y otros problemas difíciles de depurar.

:::quiz{src="03-13-posix-synchronisation.quiz.json"}:::