---
title: Ejercicios y tareas
chapter: 02-prozesse
lesson: 02-15-uebungen
order: 15
machine_translated: true
---
Ejercicios sobre el tema de los procesos:

1. ¿Cuál es la diferencia entre un programa y un proceso?
2. Mencione los tres estados principales de un proceso.
3. ¿Qué es un bloque de control de procesos (PCB) y qué información contiene?
4. Explique la diferencia entre un hilo y un proceso.
5. ¿Qué se entiende por «pseudo-paralelismo» en los procesos?
6. Describa el layout típico de un proceso en la memoria principal.
7. Explique el funcionamiento de la llamada al sistema `fork()` en Unix/Linux.
8. ¿Cuál es la finalidad de la llamada al sistema `exec()` y por qué `fork()` solo no basta para la creación de procesos?
9. ¿Qué ventajas ofrecen los hilos frente a los procesos?
10. Explique la diferencia entre Kernel-Level-Threads y User-Level-Threads.
11. Compare la creación de procesos en Unix/Linux con la de Windows.
12. Explique el concepto de Multilevel-Feedback-Queueing en la planificación.
13. Describa el funcionamiento del algoritmo de planificación Round-Robin y discuta sus ventajas e inconvenientes.
14. ¿Cómo funciona la planificación basada en prioridades en Windows? Explique las distintas clases de prioridad.
15. Explique el concepto de Gang-Scheduling en sistemas multiprocesador.
16. Implemente en Java un programa que cree varios hilos y coordine su ejecución. Utilice para ello los métodos `sleep()`, `interrupt()` y `join()`.
17. Explique el funcionamiento del Completely Fair Scheduler (CFS) en Linux. ¿Cómo se garantiza así la equidad entre los procesos?
18. Compare los distintos algoritmos de planificación (FCFS, SJF, SRTF, Round-Robin, basado en prioridades) en cuanto a su idoneidad para diferentes escenarios de aplicación (procesamiento por lotes, sistemas interactivos, sistemas en tiempo real).
19. Diseñe un método de planificación para un sistema multiprocesador que garantice tanto una buena distribución de la carga como un uso eficiente del contenido de la caché.
20. Analice las repercusiones de los distintos tamaños de porción de tiempo en la planificación Round-Robin sobre el rendimiento del sistema. Tenga en cuenta el compromiso (trade-off) entre tiempo de respuesta y overhead por cambios de contexto.

:::quiz{src="02-15-uebungen.quiz.json"}:::
