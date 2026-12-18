---
title: El Master Boot Record y las particiones
chapter: 05-dateisysteme
lesson: 05-05-master-boot-record-und-partitionen
order: 5
machine_translated: true
---
### El Master Boot Record y las particiones

El Master Boot Record (MBR) es un área especial al principio de un soporte de datos que contiene información fundamental sobre el particionado y el proceso de arranque. Consiste típicamente en:

- Un código de cargador de arranque: código ejecutable con el que se arranca el núcleo o, con más frecuencia, cargadores de sistema más potentes como GRUB.
- Una tabla de particiones
- Una firma para la identificación del MBR

Las particiones permiten dividir un soporte de datos físico en unidades lógicas que pueden contener cada una su propio sistema de archivos. Esto permite la coexistencia de distintos sistemas operativos en un mismo soporte y una organización más flexible del espacio de almacenamiento.

:::image{src="../media/plattenlayout.svg" alt="Estructura de un soporte de datos orientado a bloques: MBR con cargador de arranque y tabla de particiones, detrás las particiones y áreas libres" caption="Soporte de datos orientado a bloques: MBR, tabla de particiones y particiones"}:::

El arranque clásico (Legacy Boot) comienza con el BIOS, que lee el MBR y ejecuta su código de arranque. El código del MBR identifica la partición activa, carga su bloque de arranque y transfiere el control al sistema operativo almacenado allí. Los sistemas modernos utilizan UEFI: este normalmente no arranca a través del MBR, sino mediante la GUID Partition Table (GPT) y la partición del sistema EFI; sin embargo, por razones de compatibilidad, UEFI también puede arrancar desde discos MBR (CSM/«Legacy Support»).

Los sistemas de archivos más modernos, como ext4 o NTFS, se basan en los principios fundamentales aquí discutidos y los amplían con funciones avanzadas como el journaling, el cifrado y la asignación dinámica de I-nodes.

:::quiz{src="05-05-master-boot-record-und-partitionen.quiz.json"}:::