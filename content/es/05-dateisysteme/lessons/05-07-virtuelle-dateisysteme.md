---
title: Sistemas de archivos virtuales
chapter: 05-dateisysteme
lesson: 05-07-virtuelle-dateisysteme
order: 7
machine_translated: true
---
### Sistemas de archivos virtuales

Los sistemas de archivos virtuales (VFS) constituyen una capa de abstracción entre el software de aplicación y las diversas implementaciones de sistemas de archivos. Ofrecen una interfaz unificada para el acceso a distintos tipos de sistemas de archivos, tanto locales como basados en red.

El concepto de VFS permite a los sistemas operativos admitir varios tipos de sistemas de archivos al mismo tiempo, sin que las aplicaciones deban desarrollarse específicamente para cada sistema de archivos. Esto se logra mediante la definición de un nivel de abstracción común que estandariza las operaciones básicas como abrir, leer, escribir y cerrar archivos.

Por ejemplo, en Linux el VFS implementa una serie de estructuras de datos y funciones que todos los sistemas de archivos específicos deben implementar. Entre ellas se encuentran:

- Operaciones de superblock: gestión de todo el sistema de archivos
- Operaciones de I-node: gestión de archivos individuales
- Operaciones de archivo: manejo de archivos abiertos
- Operaciones de dentry: gestión de entradas de directorio

El VFS permite integrar sin problemas distintos sistemas de archivos en el sistema operativo. Cuando un sistema de archivos se integra (se «monta»), registra sus implementaciones específicas de las operaciones del VFS. Las aplicaciones pueden entonces acceder a los archivos a través de la interfaz unificada del VFS, independientemente de que se trate de un sistema de archivos local ext4, un sistema de archivos de red como NFS o un sistema de archivos especial como procfs.

Las ventajas del concepto VFS son diversas:

- Tratamiento consistente de archivos y directorios a través de distintos tipos de sistemas de archivos
- Posibilidad de implementar sistemas de archivos especiales para fines concretos (p. ej., procfs para información de procesos)
- Desarrollo más sencillo de nuevos sistemas de archivos
- Integración simplificada de sistemas de archivos de red

:::quiz{src="05-07-virtuelle-dateisysteme.quiz.json"}:::