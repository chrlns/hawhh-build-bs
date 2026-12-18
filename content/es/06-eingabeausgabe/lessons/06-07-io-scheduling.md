---
title: Planificación de E/S y optimización
chapter: 06-eingabeausgabe
lesson: 06-07-io-scheduling
order: 7
machine_translated: true
---
La gestión eficiente de las operaciones de entrada/salida es otro aspecto de los sistemas operativos. La planificación de E/S y la optimización buscan mejorar el rendimiento del sistema global minimizando la latencia, maximizando el rendimiento (throughput) y optimizando el uso de los recursos.

### Fundamentos de la planificación de E/S

La planificación de E/S se refiere al orden en el que se procesan las solicitudes de entrada/salida. Un planificador de E/S eficaz debe tener en cuenta distintos objetivos, a menudo en competencia entre sí:

- Minimización del tiempo de búsqueda (en discos duros mecánicos)
- Priorización de las solicitudes críticas respecto al tiempo
- Equidad entre los distintos procesos
- Maximización del rendimiento total
- Cumplimiento de las condiciones de temporización

### Algoritmos de planificación de E/S

Existen diversos algoritmos para la planificación de E/S, que se emplean según el caso de uso y las características del hardware. Los enfoques clásicos son:

#### First-Come, First-Served (FCFS)

El enfoque más sencillo procesa las solicitudes en el orden de su llegada. Aunque es justo, FCFS puede conducir a un rendimiento subóptimo, en particular en discos duros mecánicos, ya que no tiene en cuenta la localidad espacial.

#### Shortest Seek Time First (SSTF)

Este algoritmo elige la solicitud que requiere el menor tiempo de búsqueda desde la posición actual del cabezal de lectura. SSTF puede aumentar el rendimiento, pero conlleva el riesgo de inanición (starvation) de las solicitudes dirigidas a sectores muy lejanos.

#### SCAN (Elevator Algorithm)

El algoritmo SCAN desplaza el cabezal de lectura en una dirección a lo largo del disco y atiende todas las solicitudes por el camino antes de invertir la dirección. Esto reduce el tiempo de espera medio y evita la inanición.

#### C-SCAN (Circular SCAN)

Una variante de SCAN en la que el cabezal de lectura, tras alcanzar la pista extrema, regresa directamente al inicio sin atender solicitudes en el trayecto de vuelta. Esto da lugar a un tiempo de espera más uniforme para todas las pistas.

### Técnicas de optimización

Además de la planificación, existen otras técnicas para optimizar el rendimiento de E/S:

#### Caching y buffering

Al mantener en memoria principal los datos accedidos con frecuencia se pueden evitar accesos repetidos a medios de almacenamiento más lentos. El núcleo de Linux, por ejemplo, utiliza una caché para tener contenidos de archivos y metadatos en la RAM.

#### Read-Ahead y Write-Back

Las técnicas de read-ahead anticipan futuras lecturas y cargan datos proactivamente en la caché. El write-back retrasa la escritura en el disco para agrupar varias operaciones de escritura y reducir el número de operaciones físicas de E/S.

#### I/O-Merging y sorting

Las solicitudes de E/S adyacentes o superpuestas pueden agruparse para reducir el número de accesos físicos. El sorting ordena las solicitudes según su posición física en el medio de almacenamiento para minimizar el tiempo de búsqueda.

### Planificadores de E/S de Linux

El núcleo de Linux ofrece varios planificadores de E/S que pueden seleccionarse según la carga de trabajo y las características del hardware:

- CFQ (Completely Fair Queuing): Reparte equitativamente el ancho de banda de E/S disponible entre todos los procesos.
- Deadline: Garantiza una latencia máxima para las solicitudes de lectura y escritura.
- NOOP: Un planificador FIFO sencillo que se utiliza principalmente para unidades de estado sólido (SSD).

La elección del planificador óptimo depende de factores como el tipo de medio de almacenamiento, la característica de la carga de trabajo y los requisitos de las aplicaciones.

:::quiz{src="06-07-io-scheduling.quiz.json"}:::