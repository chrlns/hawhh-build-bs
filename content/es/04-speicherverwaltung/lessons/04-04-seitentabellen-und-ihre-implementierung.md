---
title: Tablas de páginas y su implementación
chapter: 04-speicherverwaltung
lesson: 04-04-seitentabellen-und-ihre-implementierung
order: 4
machine_translated: true
---
#### Tablas de páginas y su implementación

Las tablas de páginas son estructuras de datos centrales en el sistema de paginación. Almacenan la asignación de números de página virtuales a números de marco de página físicos. Cada proceso posee una tabla de páginas *propia*, que es gestionada por el sistema operativo. Una entrada de la tabla de páginas contiene típicamente:

- Número de marco de página
- Bit de validez (valid bit): indica si la página está en la memoria principal
- Permisos de acceso (read, write, execute)
- Bit de referencia: se activa cuando se accede a la página
- Bit de modificación (dirty bit): indica si la página ha sido modificada

La implementación de las tablas de páginas no es del todo sencilla, ya que con espacios de direcciones grandes pueden llegar a ser muy voluminosas. Se emplean diversas técnicas para abordar este problema:

- Tablas de páginas multinivel
- Tablas de páginas invertidas
- Técnicas de hashing

#### Tablas de páginas multinivel

Las tablas de páginas multinivel son una solución al problema de las tablas de páginas grandes en espacios de direcciones virtuales extensos. En lugar de una única tabla grande, se utilizan varias tablas más pequeñas organizadas jerárquicamente.

Por ejemplo, en un sistema de dos niveles:

- La dirección virtual se divide en tres partes: índice externo, índice interno y desplazamiento.
- El índice externo señala a una entrada de la tabla de páginas de primer nivel.
- Esta entrada apunta a una tabla de páginas de segundo nivel.
- El índice interno elige una entrada de esta tabla, que señala al marco de página real.

Este enfoque ahorra espacio de memoria, ya que no todas las tablas de segundo nivel tienen que mantenerse constantemente en memoria. Sin embargo, aumenta la complejidad y potencialmente el tiempo de la traducción de direcciones.

#### Tablas de páginas invertidas

Las tablas de páginas invertidas ofrecen un enfoque alternativo para gestionar las asignaciones de páginas, en particular para espacios de direcciones virtuales muy grandes. A diferencia de las tablas de páginas convencionales, que tienen una entrada por cada página virtual, una tabla de páginas invertida contiene una entrada por cada marco de página físico.

Cada entrada de una tabla de páginas invertida almacena:

- El número de página virtual
- El identificador de proceso (process ID) del propietario
- Información de gestión adicional

La ventaja de este enfoque es que el tamaño de la tabla es proporcional a la memoria física y no al espacio de direcciones virtual. El desafío, sin embargo, está en la búsqueda de la entrada correcta, ya que la tabla ya no puede indexarse directamente mediante la dirección virtual. Típicamente se utilizan técnicas de hashing para mejorar la eficiencia de la búsqueda.

:::quiz{src="04-04-seitentabellen-und-ihre-implementierung.quiz.json"}:::