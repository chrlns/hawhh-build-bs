---
title: Cálculo de direcciones
chapter: 04-speicherverwaltung
lesson: 04-02-adressberechnung
order: 2
machine_translated: true
---
### Cálculo de direcciones

En el cálculo de direcciones se distingue entre direcciones lógicas (virtuales) y direcciones físicas. Las direcciones lógicas son referencias a posiciones de memoria sin que se conozca su dirección real en la memoria principal. La traducción a direcciones físicas debe realizarla el sistema (sistema operativo o hardware). Las direcciones físicas, por el contrario, son las direcciones absolutas de las posiciones de memoria en la memoria principal real.

La traducción dinámica de direcciones en tiempo de ejecución es una tarea central de la Memory Management Unit (MMU). En la mayoría de los sistemas informáticos, la MMU forma parte ya de la CPU. Traduce las direcciones lógicas en direcciones reales de la memoria principal.

Un método *histórico* para la traducción de direcciones utilizaba registros de base y de límite. El registro de base contiene la dirección de inicio del área de memoria del proceso. La dirección real se calcula sumando la dirección lógica al valor del registro de base. El registro de límite define la dirección final del área de memoria del proceso y sirve para detectar violaciones de protección.

El proceso de compilar, enlazar y cargar un programa en la memoria principal ilustra los distintos niveles del cálculo de direcciones. El compilador genera primero direcciones lógicas para los distintos módulos del programa. El enlazador reúne estos módulos y genera un espacio de direcciones lógico uniforme. Solo al cargar el programa las direcciones lógicas se transforman en direcciones reales de la memoria principal mediante el ajuste del registro de base.

Estos métodos relativamente sencillos fueron sustituidos por el concepto de memoria virtual.

### Métodos sencillos de asignación y liberación

Existen diversos métodos (en parte históricos) para asignar y liberar memoria principal. En la partición fija, la memoria principal se divide en un número fijo de particiones. Cada proceso ocupa exactamente una partición. Esto permite una gestión sencilla, pero a menudo conduce a un uso ineficiente de la memoria por fragmentación interna. Hay variantes con tamaño de partición uniforme o con tamaños distintos.

La partición dinámica es más flexible. Aquí las particiones se adaptan a los procesos en número y tamaño variables. Esto permite un uso más eficiente de la memoria, pero exige algoritmos de gestión más complejos. Estrategias de colocación importantes son First-Fit (primera partición que cabe), Next-Fit (siguiente partición que cabe a partir de la última asignación) y Best-Fit (partición con menor fragmentación).

*[en progreso]*

### Aspectos de implementación

En la implementación de la gestión de memoria se emplean diversas técnicas. Una posibilidad es el uso de mapas de bits (bitmaps), en los que a cada unidad de memoria se le asigna un bit que indica su estado de ocupación. Esto permite una representación compacta, pero dificulta la búsqueda de áreas libres contiguas.

Una implementación alternativa utiliza listas enlazadas («listas de áreas libres»). Aquí, en una lista doblemente enlazada, se guardan para cada área de memoria libre la dirección inicial y la longitud. Esto facilita la gestión de áreas libres contiguas, pero exige más esfuerzo de gestión cuando hay cambios.

*[en progreso]*

Un aspecto importante de la gestión de memoria es el desplazamiento de procesos. Si no se pueden mantener todos los procesos al mismo tiempo en la memoria principal, deben implementarse mecanismos para el desplazamiento temporal a memoria secundaria (swapping).

El método más avanzado (y el más utilizado hoy en día) es la memoria virtual, que permite una división y un desplazamiento automáticos de las partes de un proceso, transparentes para el programador.