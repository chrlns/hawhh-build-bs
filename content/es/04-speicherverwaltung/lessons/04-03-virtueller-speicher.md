---
title: Memoria virtual
chapter: 04-speicherverwaltung
lesson: 04-03-virtueller-speicher
order: 3
machine_translated: true
---
La memoria virtual es un concepto importante de los sistemas operativos modernos que ofrece una abstracción de la memoria principal física. Permite ejecutar programas más grandes que la memoria principal física disponible, ya que desacopla el espacio de direcciones de un proceso de la memoria física. El principio básico consiste en mantener en la memoria principal solo las partes de un programa que se necesitan en el momento actual y almacenar el resto en un medio de almacenamiento secundario, típicamente el SSD/disco duro.

Las principales ventajas de la memoria virtual son:

- Espacios de direcciones más grandes: los programas pueden utilizar un espacio de direcciones mayor que el físicamente disponible.
- Programación simplificada: los desarrolladores no tienen que ocuparse de la gestión de la limitada memoria física.
- Multitarea mejorada: pueden mantenerse más procesos al mismo tiempo en memoria.
- Protección: cada proceso recibe su propio espacio de direcciones virtual, lo que mejora el aislamiento y, con ello, la seguridad.

La implementación de la memoria virtual se basa en dividir la memoria en pequeñas unidades que pueden intercambiarse entre la memoria principal y la memoria secundaria. Los dos enfoques principales para ello son la paginación y la segmentación, y la paginación domina en los sistemas modernos debido a su flexibilidad y eficiencia.

### Paginación

La paginación es un método de gestión de memoria en el que la memoria virtual y la memoria física se dividen en bloques del mismo tamaño. Estos bloques se denominan «páginas» (pages) en la memoria virtual y «marcos de página» (page frames) en la memoria física. Los tamaños de página típicos son 4 KiB, 8 KiB o 16 KiB, y los sistemas modernos también pueden admitir páginas más grandes.

El sistema de paginación gestiona la asignación de páginas virtuales a marcos de página físicos. Cuando un proceso accede a una dirección virtual que no se encuentra en la memoria principal, se produce un fallo de página (page fault). El sistema operativo carga entonces la página necesaria desde el disco a la memoria principal, posiblemente desplazando (expulsando) otra página.

#### Imagen de la traducción de direcciones virtuales a reales

La traducción de direcciones virtuales a físicas es un aspecto esencial del sistema de paginación. Una dirección virtual consta de dos partes:

- Número de página: identifica la página virtual
- Desplazamiento (offset): posición dentro de la página

La conversión se realiza en varios pasos:

1. Extracción del número de página de la dirección virtual
2. Búsqueda del número de marco de página correspondiente en la tabla de páginas
3. Combinación del número de marco de página con el desplazamiento para formar la dirección física

:::image{src="../media/paging-adressuebersetzung.svg" alt="Esquema de la traducción de direcciones con paginación: dirección virtual en número de página y desplazamiento, búsqueda en la tabla de páginas, combinación para formar la dirección física" caption="Traducción de direcciones en la paginación: el número de página a través de la tabla de páginas, el desplazamiento se toma sin cambios"}:::

*[en progreso]*