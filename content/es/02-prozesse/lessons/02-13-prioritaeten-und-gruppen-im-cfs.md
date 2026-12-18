---
title: Prioridades y grupos en CFS
chapter: 02-prozesse
lesson: 02-13-prioritaeten-und-gruppen-im-cfs
order: 13
machine_translated: true
---
### Prioridades y grupos en CFS

El CFS también tiene en cuenta las prioridades e implementa un concepto de agrupación para garantizar una distribución justa de los recursos.

En el CFS, las prioridades se implementan mediante una ponderación del tiempo de ejecución virtual. La fórmula para la actualización del tiempo de ejecución virtual (`vruntime`) es:

$$ \texttt{vruntime } += t \cdot ( \text{ Gewichtung basierend auf nice-Wert}) $$

Así, un valor nice bajo (prioridad más alta) produce un aumento más lento de la vruntime, mientras que un valor nice alto (prioridad más baja) produce un aumento más rápido. Esto provoca que las tareas con prioridad baja se desplacen más rápidamente hacia la derecha en el árbol rojo-negro y, por tanto, se seleccionen con menos frecuencia.

El concepto de grupos de tareas permite al CFS garantizar la equidad no solo entre tareas individuales, sino también entre grupos de tareas. Cada grupo recibe un valor de vruntime común, que se utiliza para las decisiones de planificación entre grupos. Dentro de un grupo se aplica de nuevo el algoritmo CFS para repartir el tiempo de cómputo de manera justa entre los miembros del grupo.

Una propiedad destacable del CFS es su amabilidad con los procesos intensivos en E/S. Como tales procesos a menudo se bloquean y consumen menos tiempo de CPU, tienden a permanecer a la izquierda en el árbol rojo-negro y se seleccionan preferentemente cuando están listos para ejecutar. Esto conduce a una buena capacidad de reacción del sistema con cargas de trabajo intensivas en E/S.

:::quiz{src="02-13-prioritaeten-und-gruppen-im-cfs.quiz.json"}:::
