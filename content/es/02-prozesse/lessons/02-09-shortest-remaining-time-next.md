---
title: Shortest Remaining Time Next
chapter: 02-prozesse
lesson: 02-09-shortest-remaining-time-next
order: 9
machine_translated: true
---
#### Shortest Remaining Time Next

Esta es una variante interrumpible del algoritmo SJF. Aquí se selecciona el proceso con el tiempo de ejecución restante más corto. Cuando llega un nuevo proceso, su tiempo de ejecución se compara con el tiempo restante del proceso que está en ejecución en ese momento. Si el tiempo del nuevo proceso es más corto, se interrumpe el proceso en ejecución. Este algoritmo optimiza el tiempo de respuesta para los procesos cortos, pero también puede provocar que los procesos más largos pasen hambre.

#### Round-Robin

Round-Robin es un algoritmo muy extendido para sistemas interactivos. A cada proceso se le asigna una porción de tiempo fija (Quantum). Cuando esta expira, el proceso se interrumpe y se traslada al final de la Ready-Queue. Este enfoque garantiza la equidad y evita que procesos individuales monopolicen la CPU. La elección óptima del tamaño del quantum es importante: las porciones de tiempo demasiado cortas conducen a un overhead excesivo por cambios de contexto frecuentes, mientras que las porciones de tiempo demasiado largas empeoran el tiempo de respuesta (la interactividad) para los procesos cortos.

Round-Robin se emplea a menudo en una u otra variante, frecuentemente en combinación con clases de prioridad.

:::info{title="Interrupción de procesos en ejecución"}
¿Cómo interrumpe el sistema operativo un proceso en ejecución?
Esto es posible con una interrupción de temporizador (timer interrupt): el núcleo programa el temporizador con la duración del quantum y el manejador de interrupciones del temporizador se asegura de que se llame al planificador. El planificador puede entonces seleccionar el siguiente proceso.

Por supuesto, debe asegurarse de que el proceso en ejecución no pueda desactivar ni modificar las interrupciones. En modo usuario (User Mode) esto no le es posible.
:::

#### Planificación basada en prioridades

Con este enfoque, a cada proceso se le asigna una prioridad. El planificador selecciona siempre el proceso con la prioridad más alta. Las prioridades pueden ser estáticas (asignadas de forma fija) o dinámicas (ajustadas durante el tiempo de ejecución), o una combinación de ambas (prioridad base fija con una componente dinámica). A menudo se aplica el método Round-Robin dentro de una clase de prioridad. Una extensión de este concepto es el Multilevel Feedback Queueing, en el que los procesos pueden cambiar entre distintas clases de prioridad en función de su comportamiento.

### Planificación tradicional en UNIX

La planificación tradicional en UNIX se basa en un algoritmo de retroalimentación multinivel (multilevel feedback) con Round-Robin dentro de las distintas clases de prioridad. Las prioridades se recalculan regularmente (típicamente una vez por segundo), teniendo en cuenta el consumo de CPU, un valor «Nice» y una prioridad base. Este sistema favorece a los procesos interactivos y permite a los usuarios influir en la prioridad de sus procesos ajustando el valor «Nice».

### Planificación en Windows

Windows NT también utiliza un sistema de retroalimentación multinivel con 32 clases de prioridad, divididas en dos categorías: «Tiempo real» (16-31) y «Variable» (0-15). El sistema planifica hilos en lugar de procesos. En la categoría variable, las prioridades se ajustan dinámicamente: la prioridad de un hilo aumenta cuando este espera a un suceso y disminuye cuando consume una porción de tiempo completa. Windows ofrece además APIs que permiten a los desarrolladores controlar las prioridades de los procesos y de los hilos.

:::quiz{src="02-09-shortest-remaining-time-next.quiz.json"}:::
