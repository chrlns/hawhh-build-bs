---
title: Modelo de procesos
chapter: 02-prozesse
lesson: 02-01-prozessmodell
order: 1
machine_translated: true
---
## Visión general

Los procesos son un concepto fundamental en los sistemas operativos modernos y forman la base para la ejecución de programas, que en definitiva es la tarea principal de los sistemas informáticos.

Comenzamos con el estudio del modelo de procesos, que representa la abstracción de un programa en ejecución. A continuación examinamos los distintos estados que un proceso puede atravesar durante su ciclo de vida, así como los mecanismos para la creación de procesos.

El foco se pone en el concepto de los hilos, que como procesos ligeros permiten una paralelización eficiente dentro de un proceso.

También se trata la implementación de procesos e hilos en distintos sistemas operativos, en particular en Unix/Linux y Windows. Esto nos ofrece una visión de los aspectos prácticos de la gestión de procesos en sistemas reales.

Por último, nos dedicamos al tema de la planificación de procesos. Presentaremos distintos algoritmos de planificación y evaluaremos su idoneidad para diferentes escenarios. Se dedicará una atención especial al Completely Fair Scheduler (CFS), que se emplea en los sistemas Linux modernos.

### El proceso como abstracción

Un proceso representa una abstracción en los sistemas operativos modernos. Puede definirse como un programa en ejecución, es decir, una instancia activa de un programa que se ejecuta en un ordenador. Por tanto, un programa puede estar activo en varios procesos. Considerándolo más detalladamente, un proceso es una unidad a la que se puede asignar tiempo de procesador y que es ejecutada por el procesador.

Esta unidad de actividad se puede caracterizar mediante varios componentes:

- un hilo de ejecución, representado por el contador de comandos (Program Counter), que señala la instrucción que se va a ejecutar en ese momento (o la siguiente),
- un estado, que resulta del contenido de los registros del procesador y de diversas tablas del sistema,
- así como los recursos asignados, como tiempo de CPU, memoria de trabajo y archivos abiertos (recursos).

La abstracción del proceso permite al sistema operativo ejecutar varios programas en cuasi-paralelo dividiendo dinámicamente los recursos disponibles (en particular la CPU) entre los procesos activos. Esta es la base del concepto de multiprogramación.

:::quiz{src="02-01-prozessmodell.quiz.json"}:::
