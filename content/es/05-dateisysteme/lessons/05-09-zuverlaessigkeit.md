---
title: Fiabilidad de los sistemas de archivos
chapter: 05-dateisysteme
lesson: 05-09-zuverlaessigkeit
order: 9
machine_translated: true
---
La fiabilidad de los sistemas de archivos es un aspecto importante, ya que la pérdida o corrupción de datos puede tener consecuencias graves para usuarios y aplicaciones. En particular, bloqueos del sistema o cortes de electricidad inesperados pueden provocar inconsistencias en el sistema de archivos si los datos en la caché aún no se han escrito en el soporte. Para hacer frente a estos retos se han desarrollado diversos mecanismos de comprobación y recuperación de la consistencia.

### Comprobación y recuperación de la consistencia

La idea básica de la comprobación de consistencia consiste en comparar el estado actual del sistema de archivos con el estado consistente esperado e intervenir para corregir las desviaciones. Esto se hace típicamente mediante herramientas específicas adaptadas a la respectiva estructura del sistema de archivos. Como ejemplos están `scandisk` para sistemas de archivos FAT, `chkdsk` para NTFS y `fsck` para sistemas basados en Unix.

Estas herramientas realizan una serie de comprobaciones para detectar y corregir distintos tipos de inconsistencias. Entre los problemas más frecuentes se incluyen:

- Bloques perdidos, que no están marcados ni como ocupados ni como libres
- Bloques asignados dos veces, que erróneamente están asignados a varios archivos
- Inconsistencias en las estructuras de directorios
- Atributos o metadatos de archivo defectuosos

Algunas herramientas también comprueban los bloques de datos calculando sumas de verificación y comparándolas con las sumas de verificación almacenadas en los metadatos. Esto tiene pleno sentido, ya que las discos de los discos duros mecánicos desarrollan con el tiempo defectos de superficie. Estos defectos provocan que determinados bloques del disco dejen de poder leerse. Dado que los datos útiles (es decir, los bloques de datos) representan una proporción mucho mayor del total de datos que los metadatos del sistema de archivos, es más probable que estos errores aparezcan primero en los datos útiles, los cuales no se detectarían en la comprobación de consistencia descrita arriba.

Las Solid State Disks (SSD) también envejecen con el tiempo, de modo que los bloques de datos se vuelven cada vez más difíciles de leer. Por eso, los sistemas de archivos actuales como ZFS o btrfs almacenan en principio sumas de verificación para todos los bloques de datos, de manera que estos errores se detecten al menos (aunque todavía no se corrijan).

:::quiz{src="05-09-zuverlaessigkeit.quiz.json"}:::