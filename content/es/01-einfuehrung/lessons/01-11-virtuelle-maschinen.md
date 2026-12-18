---
title: Máquinas virtuales
chapter: 01-einfuehrung
lesson: 01-11-virtuelle-maschinen
order: 11
machine_translated: true
---
### Máquinas virtuales

Las máquinas virtuales ofrecen un nivel de abstracción por encima del hardware físico y permiten la ejecución simultánea de varios sistemas operativos en un host físico. Un hipervisor (o Virtual Machine Monitor) gestiona la asignación de recursos entre las distintas máquinas virtuales.

Este enfoque ofrece ventajas considerables en cuanto a aislamiento y uso de recursos. Distintos sistemas operativos pueden funcionar uno junto a otro sobre el mismo hardware, sin influirse mutuamente. Esto resulta especialmente útil en entornos de servidor, donde permite una consolidación eficiente de recursos.

Los desafíos de las máquinas virtuales residen en la sobrecarga debida a la capa de abstracción adicional y en la compleja gestión de recursos y la planificación por parte del hipervisor. Nos ocuparemos del tema de la virtualización en el [Capítulo 8: Virtualización](../../pages/08-virtualisierung/08-01-vorteile.html).

### Enfoques híbridos

En la práctica, muchos sistemas operativos modernos utilizan enfoques híbridos que combinan propiedades de distintas estructuras. El núcleo de Linux, por ejemplo, aunque en un principio fue concibido como monolítico, ha adoptado mediante la introducción de módulos del kernel cargables algunas propiedades de un sistema modular.

Windows NT y macOS (Darwin) son otros ejemplos de núcleos híbridos que intentan aprovechar las ventajas de distintos enfoques. Combinan un núcleo pequeño con servicios adicionales que en parte se ejecutan en modo kernel y en parte en modo usuario.

Estos enfoques híbridos aspiran a un compromiso entre rendimiento, flexibilidad y mantenibilidad. Permiten aprovechar las ventajas de distintas estructuras y, al mismo tiempo, minimizar sus respectivos inconvenientes.

La elección de la estructura del sistema operativo depende de diversos factores, entre ellos la plataforma de destino, los requisitos de rendimiento y la flexibilidad deseada. Cada enfoque tiene sus fortalezas y debilidades específicas.

Un sistema operativo para un sistema informático fijado de forma definida, p. ej. un diseño empotrado (embedded design), quizá con escasos recursos, posiblemente se gestione de forma más razonable con un núcleo monolítico fijado de forma definida que con un micro kernel flexible, pero más complejo.

:::quiz{src="01-11-virtuelle-maschinen.quiz.json"}:::