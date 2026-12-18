---
title: Layout típico de un proceso en la memoria principal
chapter: 02-prozesse
lesson: 02-02-typisches-prozesslayout-im-hauptspeicher
order: 2
machine_translated: true
---
### Layout típico de un proceso en la memoria principal

A cada proceso se le asigna un espacio de direcciones en la memoria principal. Tipicamente se trata de un *espacio de direcciones virtual* (véase la sección Memoria virtual), que prevée para cada proceso un espacio de direcciones propio y completo. El layout de un proceso en la memoria principal sigue habitualmente una estructura determinada que comprende varios segmentos.

Esta segmentación sirve para gestionar de forma eficiente la memoria del proceso y admite conceptos importantes como la protección de datos y el aislamiento de memoria entre distintos procesos. La gestión de memoria se tratará con más detalle en el capítulo Gestión de memoria.

Un layout típico de un proceso consta de los siguientes segmentos:

- Código de programa (segmento de texto/código): contiene las instrucciones ejecutables del programa, de solo lectura, pero memoria ejecutable
- Datos (segmento Data): incluye variables globales y datos estáticos, inicializados y no inicializados (segmento BSS)
- Montículo (segmento Heap): área para memoria asignada dinámicamente en tiempo de ejecución (`malloc()` y `free()`)
- Pila (segmento Stack): almacena variables locales, parámetros de llamada y de función y direcciones de retorno, así como argumentos del programa y variables de entorno
- Regiones con memoria mapeada: áreas en las que, por ejemplo, se pueden mapear archivos grandes o funciones de bibliotecas

El área de código de programa suele ser de solo lectura, mientras que los demás segmentos son legibles y escribibles a la vez. Además, según la arquitectura del procesador, los segmentos pueden estar marcados como ejecutables o no ejecutables. Esto puede aumentar la seguridad, ya que, por ejemplo, el código introducido sigilosamente en la pila no puede ejecutarse (véase el capítulo [Aspectos de seguridad](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

En algunas arquitecturas el montículo crece de direcciones bajas a altas, mientras que la pila crece en dirección opuesta (véase la figura Layout típico de memoria para programas en C).

:::image{src="../media/prozesslayout.svg" alt="Layout simplificado de un proceso: pila arriba, montículo, datos, código de programa abajo" caption="Imagen simplificada con una visión general del layout del proceso"}:::

:::image{src="images/Memory-Layout-of-C-Program.png" alt="Layout de memoria típico para programas en C (fuente: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)" caption="Layout de memoria típico para programas en C (fuente: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)"}:::

### Implementación de procesos: tabla de procesos / bloque de control de procesos (PCB)

La gestión de los procesos por parte del sistema operativo se realiza mediante estructuras de datos especiales, en particular la tabla de procesos y el bloque de control de procesos (PCB). La tabla de procesos contiene, para cada proceso activo, una entrada que apunta al PCB correspondiente. El bloque de control de procesos es una estructura de datos compleja que almacena toda la información relevante sobre un proceso.

En un sistema Unix típico, el PCB contiene, entre otros, los siguientes campos:

- ID de proceso (PID), PID del padre (PPID), ID de usuario (UID), ID de grupo (GID)
- Estado del proceso (Running, Ready, Blocked, etc.) y prioridad
- Gestión de memoria (punteros a los segmentos de texto, datos y pila, tablas de páginas)
- Gestión de archivos (tabla de descriptores de archivos, directorio de trabajo, directorio raíz)
- Información de contexto (contenido de los registros del último cambio de contexto, contador de programa, puntero de pila, estado de la FPU)
- Información de planificación (quantum de tiempo, última hora de ejecución, tiempo de CPU)
- Gestión de señales (máscaras de señales, señales pendientes)
- ID de grupo de procesos
- Información de contabilidad (tiempo de CPU, tiempo real, tiempos de los procesos hijo)

:::quiz{src="02-02-typisches-prozesslayout-im-hauptspeicher.quiz.json"}:::
