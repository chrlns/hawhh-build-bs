---
title: Soportes de datos y concepto de bloque
chapter: 05-dateisysteme
lesson: 05-03-datentraeger-und-blockkonzept
order: 3
machine_translated: true
---
### Soportes de datos y concepto de bloque

Los sistemas de archivos se implementan sobre soportes de datos físicos como discos duros, SSD, memorias USB o tarjetas de memoria. Estos soportes suelen proporcionar un área de memoria lineal que se divide en bloques. Un bloque (a veces llamado también sector) es la unidad direccionable más pequeña y típicamente tiene un tamaño de 512 bytes o 4 kilobytes. La direccionación se realiza de forma lineal mediante números de bloque.

Como unidad mínima de organización, los sistemas de archivos suelen utilizar también bloques que corresponden a un bloque físico del soporte o a un múltiplo de este. Estos bloques también se denominan bloques *lógicos*.

La elección del tamaño de bloque lógico es un aspecto importante en la implementación de un sistema de archivos. Un tamaño de bloque demasiado grande puede provocar desperdicio de espacio en archivos pequeños, mientras que un tamaño de bloque demasiado pequeño origina un elevado esfuerzo de gestión, especialmente con archivos grandes. Los tamaños de bloque típicos van desde 1 KiB (UNIX clásico) hasta 64 KiB (MS-DOS/Windows), siendo 4 KiB un tamaño estándar de uso frecuente.

Para organizar los archivos de forma eficiente en los soportes de datos, los sistemas de archivos emplean distintos métodos de asignación. Entre ellos se encuentran la asignación continua, la asignación mediante lista encadenada y el uso de tablas de asignación de archivos (FAT) o I-nodes. Estos métodos permiten al sistema operativo reflejar la estructura lógica de archivos y directorios sobre la estructura física de los bloques del soporte.

La implementación de un sistema de archivos también incluye estructuras específicas como el Master Boot Record (MBR), las particiones y el superblock. El MBR contiene información importante sobre el arranque del sistema y el particionado del soporte. Cada partición puede alojar su propio sistema de archivos, lo que permite flexibilidad en la organización de los datos. El superblock de un sistema de archivos contiene información crítica sobre su estructura y propiedades. Con frecuencia, los sistemas de archivos guardan copias del superblock en distintas partes del sistema de archivos para poder reconstruir el sistema de archivos en caso de defectos de hardware, como errores de superficie de los discos duros.

:::quiz{src="05-03-datentraeger-und-blockkonzept.quiz.json"}:::