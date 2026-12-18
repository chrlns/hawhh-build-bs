---
title: Gang-Scheduling
chapter: 02-prozesse
lesson: 02-11-gang-scheduling
order: 11
machine_translated: true
---
### Gang-Scheduling

El Gang-Scheduling es una técnica desarrollada específicamente para optimizar hilos que se comunican entre sí con frecuencia. Con este método, los hilos que pertenecen juntos se consideran como un grupo («gang») y se planifican de forma conjunta.

El objetivo principal del Gang-Scheduling es hacer que todos los miembros de un grupo se ejecuten al mismo tiempo en distintas CPUs, siempre que haya suficientes CPUs disponibles. Esto significa que todos los hilos en todas las CPUs implicadas comienzan y terminan sus porciones de tiempo de forma sincronizada.

La gran ventaja de este enfoque reside en la reducción de los tiempos de espera en la comunicación entre hilos. Como todos los hilos de un grupo están activos al mismo tiempo, no tienen que esperar a que otros hilos de su grupo reciban tiempo de CPU. Esto puede aumentar considerablemente la eficiencia de las aplicaciones que dependen en gran medida de la comunicación entre hilos.

El Gang-Scheduling puede ser especialmente útil en entornos con procesamiento paralelo intensivo, como cálculos científicos o ciertas operaciones de bases de datos. Desde el punto de vista de la eficiencia de la caché, este método puede ser subóptimo cuando los procesos no disponen de una caché común (grande) y los datos compartidos por los hilos deben mantenerse sincronizados en distintas cachés de procesador.

:::quiz{src="02-11-gang-scheduling.quiz.json"}:::
