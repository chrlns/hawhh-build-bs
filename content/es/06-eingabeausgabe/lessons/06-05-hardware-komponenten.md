---
title: Comentarios sobre componentes de hardware individuales
chapter: 06-eingabeausgabe
lesson: 06-05-hardware-komponenten
order: 5
machine_translated: true
---
El estudio de componentes de hardware específicos es importante para comprender los sistemas operativos modernos, ya que estos componentes influyen de forma determinante en el rendimiento y la funcionalidad del sistema global. En este apartado nos ocuparemos de los medios de almacenamiento fijo, los relojes y temporizadores, así como de los dispositivos de salida, y examinaremos su importancia para los sistemas operativos.

### Almacenamiento fijo

Los medios de almacenamiento fijo constituyen la columna vertebral del almacenamiento persistente de datos en los sistemas informáticos. Se pueden clasificar, a grandes rasgos, en dos categorías: discos duros mecánicos y unidades de estado sólido (SSD).

#### Discos duros mecánicos

Los discos duros mecánicos, también conocidos como Hard Disk Drives (HDD), se basan en discos magnéticos rotatorios. El acceso a los datos se realiza mediante cabezales de lectura/escritura móviles, lo que da lugar a tiempos de acceso y velocidades de transferencia característicos, limitados por la mecánica.

El acceso a los discos duros requiere algoritmos complejos que deben tener en cuenta factores como la posición de la pista, el número de sector y los movimientos del cabezal. Los sistemas operativos suelen implementar algoritmos de planificación como SCAN o C-SCAN para optimizar la eficiencia de los accesos al disco.

#### Unidades de estado sólido (SSD)

Las unidades de estado sólido representan una generación más reciente de medios de almacenamiento basados en tecnología de memoria flash. A diferencia de los HDD, las SSD no tienen partes móviles, lo que se traduce en tiempos de acceso mucho menores y mayores velocidades de transferencia.

Las SSD ofrecen acceso aleatorio a los datos, lo que simplifica la implementación de mecanismos de acceso. Sin embargo, plantean nuevos retos para el sistema operativo, en particular en el ámbito del wear leveling. Dado que las celdas de memoria de las SSD tienen un número limitado de ciclos de escritura, los algoritmos del controlador deben garantizar una distribución homogénea de las escrituras para maximizar la vida útil del medio.

### Relojes y temporizadores

Los relojes y los temporizadores son de importancia decisiva para los siguientes aspectos del sistema operativo:

- Planificación de procesos: las porciones de tiempo de los procesos son controladas por temporizadores.
- Gestión de los tiempos de espera de recursos de hardware
- Control de la tasa de refresco en las salidas gráficas
- Sincronización de procesos e hilos
- Equilibrado de las colas del sistema

Los sistemas operativos distinguen aquí entre tiempo absoluto (hora del sistema) y tiempo relativo (intervalos de tiempo para operaciones específicas).

#### Implementación en Linux

En el núcleo de Linux, el tiempo se mide principalmente mediante la interrupción del temporizador del sistema. Esta interrupción se genera con una frecuencia fija, denominada *tick rate*, que está definida por la constante HZ. Los valores típicos de HZ se sitúan entre 100 y 1000 Hz, según la arquitectura del sistema y su configuración.

La interrupción del temporizador cumple varias tareas importantes:

- Actualización del tiempo de actividad del sistema y del reloj del sistema
- Equilibrado de las run queues en sistemas multiprocesador
- Comprobación de las porciones de tiempo de los procesos e inicio de cambios de tarea
- Arranque de otros temporizadores basados en software
- Actualización de las estadísticas del sistema

La elección de la tick rate óptima es un compromiso entre la precisión de la medición del tiempo y la sobrecarga del sistema causada por interrupciones frecuentes. Con una tick rate alta, los temporizadores funcionan con más precisión y el sistema responde de forma más interactiva a las entradas externas; sin embargo, el rendimiento total será menor debido a la mayor sobrecarga de interrupciones. Con una tick rate baja, los temporizadores funcionan de forma cada vez menos precisa y el sistema deja de responder de forma tan interactiva. A cambio, el rendimiento total será mayor en procesos intensivos en cómputo.

:::quiz{src="06-05-hardware-komponenten.quiz.json"}:::