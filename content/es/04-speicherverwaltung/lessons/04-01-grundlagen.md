---
title: Fundamentos
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
machine_translated: true
---
## Resumen

La gestión eficiente de la memoria principal, como recurso esencial junto al procesador, es una tarea importante de un sistema operativo. En este capítulo nos ocuparemos en profundidad de los conceptos y las técnicas de la gestión de memoria en los sistemas operativos modernos.

Comenzaremos con los requisitos fundamentales de la gestión de la memoria principal y examinaremos diversos métodos de cálculo de direcciones. En el proceso veremos cómo han evolucionado los conceptos de direcciones lógicas y físicas y qué papel desempeña la Memory Management Unit (MMU) en la traducción de direcciones.

Un eje central del capítulo es el concepto de memoria virtual, que permite ejecutar programas más grandes que la memoria principal física disponible. Investigaremos el método de paginación en detalle, incluidos el funcionamiento de las tablas de páginas y del Translation Lookaside Buffer (TLB).

Dedicaremos especial atención a las distintas estrategias para gestionar la memoria virtual, en particular las estrategias de reemplazo y de asignación de memoria. Discutiremos cómo estas estrategias afectan al rendimiento del sistema y cómo pueden evitarse fenómenos como el thrashing.

Para finalizar, echaremos un vistazo a la implementación práctica de la gestión de memoria en sistemas operativos habituales como Unix y Windows.

### Thrashing

El thrashing es un estado en el que un sistema pasa la mayor parte de su tiempo únicamente desplazando y volviendo a cargar páginas, en lugar de realizar trabajo útil. Se produce cuando los conjuntos de trabajo (working sets) combinados de todos los procesos activos superan la memoria principal física: los fallos de página (page faults) aumentan, el sistema sigue desplazando páginas, los fallos vuelven a aumentar — un círculo vicioso. Los síntomas típicos son una alta tasa de desplazamiento con una baja carga de CPU al mismo tiempo. Como medidas de contrarresto están el control de carga (reducción de los procesos activos, p. ej. mediante suspensión) y los modelos de working set y de frecuencia de fallos de página (page fault frequency), en los que se observa la tasa de fallos de página y la asignación de memoria se adapta a ella.

### Requisitos de la gestión de la memoria principal

La gestión de la memoria principal en los sistemas operativos modernos debe cumplir diversos requisitos centrales. Una tarea esencial es la asignación y liberación automáticas de memoria principal para los procesos. Esto libera al programador de la gestión manual de la memoria y aumenta la eficiencia del uso de la memoria. Otro requisito importante es la reubicabilidad (relocalización) del código de programa en la memoria principal. Esto permite un uso flexible de la memoria disponible, pero exige un cálculo dinámico de direcciones en tiempo de ejecución.

El encapsulamiento de cada proceso mediante espacios de direcciones separados también es esencial para garantizar la protección y el control de acceso. De este modo se impide que los procesos accedan sin permiso al área de memoria de otros procesos. Por último, la gestión de la memoria principal también debe admitir el desplazamiento automático de procesos. Esto permite mantener en el sistema, al mismo tiempo, más procesos de los que la memoria principal física disponible lo permite.

:::quiz{src="04-01-grundlagen.quiz.json"}:::