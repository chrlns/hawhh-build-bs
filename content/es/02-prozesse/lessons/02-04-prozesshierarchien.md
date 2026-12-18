---
title: Jerarquías de procesos
chapter: 02-prozesse
lesson: 02-04-prozesshierarchien
order: 4
machine_translated: true
---
### Jerarquías de procesos

En los sistemas Unix, los procesos forman una estructura jerárquica. Cada proceso tiene un ID de proceso (PID) único y, con excepción del proceso init (PID 1 o 0), es hijo de otro proceso. Esta relación padre-hijo se mantiene durante toda la vida de los procesos. La jerarquía de procesos en Unix comienza con el proceso init, que se inicia como primer proceso durante la inicialización del sistema. Todos los demás procesos son descendientes directos o indirectos de este proceso init. Esta jerarquía permite una gestión estructurada de los procesos y admite conceptos como los grupos de procesos.

Pero ¿qué ocurre con los procesos hijo cuando termina un proceso padre? Esto no es un problema: cuando un proceso padre termina, sus procesos hijo se asignan normalmente al proceso init.

### Terminación de procesos

La finalización de un proceso, también denominada terminación de procesos, puede ocurrir por diversas razones. Básicamente se distingue entre terminación voluntaria e involuntaria. La terminación voluntaria se produce cuando un proceso ha completado con éxito su tarea o cuando él mismo ha detectado un error y decide finalizar. La terminación involuntaria puede ser provocada por el sistema operativo debido a errores graves (por ejemplo, violaciones de acceso a memoria) o por otros procesos mediante llamadas al sistema especiales (como `kill`[^fn1] en UNIX o `TerminateProcess`[^fn2] en Windows). Al terminar un proceso, se liberan todos los recursos ocupados por el proceso, incluida la memoria de trabajo, los archivos abiertos y los búferes de E/S. El sistema operativo se asegura de que todos los procesos hijo del proceso terminado sean finalizados o asignados a otro proceso (típicamente al proceso init), para evitar procesos huérfanos.


[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess

:::quiz{src="02-04-prozesshierarchien.quiz.json"}:::
