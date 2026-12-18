---
title: Hilos
chapter: 02-prozesse
lesson: 02-05-threads
order: 5
machine_translated: true
---
Los hilos, también denominados «procesos ligeros», representan otra abstracción en los sistemas operativos modernos. Un hilo puede definirse como un subproceso independiente que se ejecuta dentro de un proceso normal (programa). A diferencia de los procesos completos, todos los hilos de un proceso comparten el mismo espacio de direcciones, lo que les permite acceder a variables y recursos comunes. Cada hilo dispone de su propio contador de programa, su pila y su información de estado, lo que se denomina un «hilo de ejecución» propio (de ahí también el término *hilo*).

### Diferencias entre procesos e hilos

Los hilos tienen algunas ventajas respecto a los procesos:

- Programación simplificada de acciones paralelas dentro de un programa de aplicación: en muchos lenguajes de programación es más sencillo iniciar nuevos hilos dentro del proceso y trabajar con ellos (por ejemplo, la clase `Thread` en Java).
- Colaboración eficiente a través de la memoria común del proceso: como todos los hilos comparten el espacio de direcciones del proceso padre, por ejemplo se pueden utilizar variables de forma conjunta. Aunque aquí haya que emplear estructuras de sincronización, este tipo de cooperación es más eficiente para muchos problemas que a nivel de procesos (por ejemplo, mediante pipes).
- Ejecución más rápida de acciones paralelas gracias a una creación y una finalización de hilos más rápidas en comparación con los procesos: como al crear hilos hay que reservar menos áreas de memoria (solo la pila), la creación de hilos suele ser más rápida que la de nuevos procesos.
- Cambio más rápido entre hilos de un proceso que entre procesos distintos: el cambio de contexto entre hilos de un proceso se realiza algo más rápido, ya que en el procesador básicamente solo hay que cambiar el contador de programa, el puntero de pila y los demás registros.

Aunque los hilos y los procesos representan ambos unidades de ejecución, hay que tener en cuenta también estos aspectos:

- Uso de recursos: un proceso es un contenedor de recursos y puede contener varios hilos. Los hilos dentro de un proceso comparten estos recursos, incluido el espacio de direcciones, los archivos abiertos y los recursos del sistema.
- Aislamiento: los procesos ofrecen un aislamiento mayor, ya que un error en un proceso normalmente no afecta directamente a otros procesos. En el caso de los hilos, un error en un hilo puede afectar a todo el proceso.

Una analogía útil para ilustrar la relación entre procesos e hilos es la comparación con una casa (proceso) y sus habitantes (hilos). La casa pone a disposición de sus habitantes las instalaciones (recursos), mientras que los habitantes las utilizan de forma conjunta y actúan dentro de la casa.

:::quiz{src="02-05-threads.quiz.json"}:::
