---
title: Ejemplos de sistemas de archivos
chapter: 05-dateisysteme
lesson: 05-08-dateisystem-beispiele
order: 8
machine_translated: true
---
Con el paso del tiempo, la evolución de los sistemas de archivos ha dado lugar a diversas implementaciones, cada una con sus ventajas e inconvenientes particulares. Dos ejemplos que sentaron las bases de los sistemas de archivos modernos son el sistema de archivos UNIX-V7 y el sistema de archivos Linux ext2.

### Sistema de archivos UNIX-V7

El sistema de archivos UNIX-V7, introducido en 1979, definió principios fundamentales que todavía hoy se aplican en muchos sistemas de archivos modernos. Se caracteriza por los siguientes rasgos principales:

- Archivos orientados a bytes (streams) que se gestionan mediante I-nodes
- Estructura de partición con bloque de arranque, superblock, tabla de I-nodes y área de bloques de datos
- Uso de I-nodes para almacenar información de los archivos

Un concepto central del sistema de archivos UNIX-V7 es el uso de I-nodes. Cada I-node contiene los atributos de un archivo además de punteros a sus bloques de datos correspondientes. Para archivos pequeños, los primeros m bloques de disco (típicamente 10 o 12) se referencian directamente en el I-node. En archivos más grandes se emplean bloques indirectos, que remiten a otras tablas de punteros y permiten así gestionar archivos más extensos.

*[en progreso]*

Una propiedad notable del sistema de archivos UNIX-V7 es la posibilidad de montar («mount») cualquier partición (cualquier sistema de archivos) en un punto arbitrario de la jerarquía de directorios. Esto permite una organización flexible del sistema de archivos global a través de varios soportes de datos físicos.

La búsqueda de un archivo, por ejemplo `/usr/ast/mbox`, se realiza paso a paso recorriendo la estructura de directorios, donde cada paso requiere un acceso a un I-node y posiblemente varios accesos a bloques de datos.

### Sistema de archivos Linux ext2

El Second Extended Filesystem (ext2) se desarrolló como sucesor del Extended Filesystem (ext) para Linux y durante mucho tiempo fue el sistema de archivos estándar para muchas distribuciones de Linux. Se basa en los principios del sistema de archivos UNIX-V7, pero introduce mejoras para aumentar la escalabilidad y admitir sistemas de archivos y archivos más grandes.

Ext2 organiza el soporte en grupos de bloques, lo que facilita la gestión de sistemas de archivos grandes y mejora el rendimiento, ya que los datos y metadatos relacionados se almacenan más cerca entre sí.

*[en progreso]*

Cada grupo de bloques contiene una copia del superblock y de los descriptores de grupo, seguidos del bitmap de bloques, el bitmap de I-nodes, la tabla de I-nodes y los bloques de datos.

Ext2 amplía el concepto de I-node introduciendo campos adicionales para atributos extendidos y listas de control de acceso (ACL). Esto permite un control más fino de los permisos de acceso a archivos y admite los requisitos de seguridad modernos.

Otra ventaja de ext2 es su robustez frente a bloqueos del sistema. Aunque no implementa journaling (esto se introdujo recién con su sucesor ext3), ofrece herramientas como `e2fsck` para comprobar y reparar el sistema de archivos tras fallos del sistema inesperados.

### Zettabyte File System (ZFS)

*[en progreso]*