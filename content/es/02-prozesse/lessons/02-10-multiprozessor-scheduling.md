---
title: Planificación multiprocesador
chapter: 02-prozesse
lesson: 02-10-multiprozessor-scheduling
order: 10
machine_translated: true
---
Los algoritmos de planificación examinados hasta ahora partían de la idea de que la CPU es un recurso único, que está ocupado o no lo está. Sin embargo, esto generalmente no corresponde a la realidad, ya que hoy en día hasta los microcontroladores están equipados con varios núcleos de CPU. En el caso más simple, se trata de dos o más núcleos de CPU homogéneos, de modo que el recurso CPU se multiplica. El planificador debe ahora repartir los procesos listos para ejecutar entre varios núcleos de manera que estos queden igualmente cargados. En caso necesario, los procesos en ejecución también deberán trasladarse a otro núcleo. Al hacerlo, el planificador debe tener en cuenta también la eficiencia de las cachés del procesador, que al trasladarse a otro núcleo pueden quedar inválidas. Además, se debe tener en cuenta el consumo eléctrico (importante en particular para dispositivos móviles) y el calor generado, ya que este último es cada vez más el factor que limita el rendimiento en los sistemas informáticos.

Las CPU más complejas para sistemas de escritorio o dispositivos móviles disponen de varios tipos de núcleos de CPU, por ejemplo, núcleos más débiles que necesitan poca energía y núcleos potentes para exigir el máximo rendimiento. Por tanto, conciliar los distintos requisitos en núcleos de CPU heterogéneos supone todo un desafío.

### Multiprocesamiento simétrico (SMP)

*[en progreso]*

### Compartición de tiempo con colas de prioridad compartidas

Con este enfoque, el sistema utiliza una única Ready-Queue compartida, con colas de prioridad, para todas las CPUs disponibles. En cuanto una CPU queda libre, se le asigna el proceso (o hilo) de prioridad más alta de la cola compartida.

Este método ofrece la ventaja de una implementación sencilla y una buena distribución de la carga, ya que todas las CPUs pueden acceder en pie de igualdad al conjunto completo del grupo de procesos disponibles. Sin embargo, puede provocar problemas cuando los procesos cambian frecuentemente entre distintas CPUs, lo que puede perjudicar la eficiencia de la caché. También en sistemas con núcleos de CPU heterogéneos es desfavorable una cola compartida.

### Compartición de tiempo con colas de prioridad propias

A diferencia del enfoque anterior, en este método cada CPU dispone de sus propias colas de prioridad. En la creación, un proceso (o hilo) se asigna inicialmente a una CPU determinada, típicamente a la que tenga la cola más corta.

Una ventaja esencial de este enfoque es la mejor afinidad con la caché, ya que los procesos normalmente se ejecutan en la misma CPU y así pueden beneficiarse de datos ya presentes en la caché. Para garantizar una carga uniforme, se permite que una CPU «robe» procesos de otras CPUs (Work Stealing) si sus propias colas están completamente vacías.
