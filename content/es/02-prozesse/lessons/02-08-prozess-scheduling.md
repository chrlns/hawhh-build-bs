---
title: Planificación de procesos
chapter: 02-prozesse
lesson: 02-08-prozess-scheduling
order: 8
machine_translated: true
---
La planificación de procesos es una tarea importante de los sistemas operativos, cuya finalidad es repartir de forma eficiente los recursos disponibles, en particular el tiempo de CPU, entre procesos que compiten entre sí. El planificador de procesos es el componente del sistema operativo que decide qué proceso recibe la CPU, cuándo y durante cuánto tiempo. Estas decisiones tienen una gran influencia en el rendimiento y la eficiencia globales del sistema.

Los objetivos de la planificación de procesos varían según el tipo de sistema:

- Para todos los sistemas: equidad, aplicación de políticas (policy enforcement) y equilibrio
- Para sistemas de procesamiento por lotes: maximización del rendimiento y minimización del tiempo de retorno
- Para sistemas interactivos: minimización del tiempo de respuesta y garantía de proporcionalidad
- Para sistemas en tiempo real: cumplimiento de plazos (deadlines) y previsibilidad

Es importante tener en cuenta que, según el «teorema de la comida gratis» (No Free Lunch Theorem, Wolpert/Macready 1997), no existe un algoritmo de planificación universalmente óptimo que sea igualmente adecuado para todos los casos de aplicación. Por lo tanto, las estrategias de planificación deben adaptarse a los requisitos específicos de cada sistema.

### Algoritmos de planificación

En esta sección examinamos algunos algoritmos de planificación simples (o incluso históricos) para hacernos una idea de cómo funcionan y qué problemas fundamentales deben resolver.

#### First-Come First-Served (FCFS)

El algoritmo FCFS es un algoritmo de planificación sencillo y no interrumpible (no preemptivo). Los procesos se procesan simplemente en el orden de su llegada a la Ready-Queue (cola de procesos listos para ejecutar). Las personas conocen este algoritmo de su vida cotidiana, por ejemplo, al esperar en la caja del supermercado. Aunque FCFS es fácil de implementar, tiene el inconveniente de que incluso los procesos de ejecución corta pueden tener que esperar mucho tiempo a su ejecución si quedan detrás de un proceso largo en la cola. Esto puede conducir a un uso ineficiente de la CPU, en particular cuando a procesos intensivos en CPU siguen procesos intensivos en E/S, porque durante el tiempo en que el proceso intensivo en E/S espera al hardware, otro proceso podría estar calculando. Por lo tanto, no solo es subóptimo el rendimiento global del tiempo de cómputo, sino que además los demás recursos de hardware no se aprovechan de forma óptima.

#### Shortest Job First (SJF)

SJF es un algoritmo no interrumpible que selecciona como siguiente el proceso con el tiempo de ejecución esperado más corto. Este enfoque minimiza el tiempo de espera medio para un conjunto dado de procesos. Sin embargo, SJF requiere que los tiempos de ejecución de los procesos se conozcan de antemano, lo que en la práctica a menudo no es así (típicamente solo en sistemas de procesamiento por lotes como las grandes computadoras; en los sistemas en tiempo real en cambio se emplea la variante interrumpible Shortest Remaining Time Next, véase la siguiente lección). Además, existe el riesgo de que los procesos con tiempo de ejecución largo pasen hambre (starvation) si llegan constantemente trabajos más cortos. SJF por sí solo por tanto casi nunca es viable, salvo que existan reglas que, por ejemplo, limiten el tiempo de espera máximo.

:::image{src="../media/scheduling-gantt.svg" alt="Diagrama de Gantt: FCFS con un tiempo de espera largo por el efecto convoy frente a SJF con los trabajos cortos primero" caption="Por qué SJF da un tiempo de espera medio menor que FCFS (valores de ejemplo)"}:::

:::quiz{src="02-08-prozess-scheduling.quiz.json"}:::
