---
title: Micro núcleos
chapter: 01-einfuehrung
lesson: 01-10-mikrokerne
order: 10
machine_translated: true
---
### Micro núcleos

Como reacción a los inconvenientes de los sistemas monolíticos se desarrolló el enfoque de micro kernel. En esta estructura, el núcleo contiene solo las funciones mínimamente necesarias, mientras que la mayor parte de los servicios del sistema operativo se traslada al modo usuario.

El micro kernel se encarga típicamente de tareas fundamentales como la gestión de procesos, la comunicación simple entre procesos y la gestión básica de memoria. Otros servicios, como sistemas de archivos, controladores de dispositivos y protocolos de red, se ejecutan como procesos separados en modo usuario (o en un modo con permisos reducidos, por ejemplo, el anillo 1/2 en la arquitectura x86).

Esta estructura modular ofrece varias ventajas. Mejora la estabilidad del sistema, ya que un error en un servicio no necesariamente prejudica todo el sistema. Por ejemplo, un servicio que se ha bloqueado puede ser reiniciado sencillamente por el núcleo. Los servicios se ejecutan de forma separada; el acceso de un servicio a otro solo es posible a través de interfaces definidas. Además, la estructura modular facilita la ampliabilidad y la mantenibilidad del sistema, ya que los componentes pueden sustituirse o actualizarse más fácilmente.

Sin embargo, el precio de esta flexibilidad es, en comparación con el núcleo monolítico, a menudo un menor rendimiento debido a la sobrecarga producida por los frecuentes cambios de contexto (es decir, el cambio entre programas en ejecución) y por la comunicación entre procesos (comunicación entre programas en ejecución). El cambio entre distintos niveles de permisos, p. ej. entre el anillo 0 y el anillo 3, era en las antiguas arquitecturas de procesadores desfavorable desde el punto de vista del rendimiento, ya que en muchos casos, en estos cambios, había que invalidar las cachés para que no se visualizaran accidentalmente datos de un nivel de permisos en otro. Hoy, mediante el marcado (tagging) de las líneas de caché, esto en general ya no es necesario (ARM 2009).

Ejemplos conocidos de sistemas de micro kernel son MINIX[^fn1] y GNU Hurd[^fn2].

### Modelo cliente-servidor

El modelo cliente-servidor amplía el concepto de micro kernel y es especialmente adecuado para sistemas distribuidos y grandes clústeres de ordenadores. En esta estructura, el sistema se basa en un micro kernel, pero los servicios pueden proporcionarse a través de una red.

Esta arquitectura permite una gran escalabilidad y flexibilidad, ya que los servicios pueden añadirse o eliminarse dinámicamente e incluso distribuirse a lo largo de varias máquinas físicas. Resulta especialmente apropiado para aplicaciones en entornos distribuidos y escenarios de computación en la nube.

Los desafíos de este modelo residen en la complejidad de la comunicación y la sincronización entre los componentes distribuidos, así como en latencias definitivamente mayores en la comunicación de red.


[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/

:::quiz{src="01-10-mikrokerne.quiz.json"}:::