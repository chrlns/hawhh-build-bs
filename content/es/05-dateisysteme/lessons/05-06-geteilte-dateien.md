---
title: Archivos compartidos
chapter: 05-dateisysteme
lesson: 05-06-geteilte-dateien
order: 6
machine_translated: true
---
El uso compartido de archivos por varios usuarios o procesos es un aspecto importante de la funcionalidad de los sistemas de archivos. Esto se hace posible mediante varios mecanismos como los *Hard Links* y *Soft Links*, así como los sistemas de archivos virtuales.

### Hard Links y Soft Links

Los enlaces (links) son un concepto en los sistemas de archivos basados en Unix que permite acceder a un archivo con distintos nombres o desde distintos lugares del sistema de archivos. Hay dos tipos principales de enlaces: Hard Links y Soft Links (también conocidos como enlaces simbólicos).

Los Hard Links son referencias directas a los datos físicos de un archivo. Técnicamente, un Hard Link es una entrada de directorio adicional que apunta al mismo I-node que el archivo original. Esto significa que varios nombres de archivo pueden representar en realidad el mismo archivo. Los Hard Links tienen algunas propiedades importantes:

- Solo pueden crearse dentro del mismo sistema de archivos.
- El archivo original permanece mientras al menos un Hard Link haga referencia a él.
- Los cambios en el archivo realizados a través de un Hard Link son visibles de inmediato para todos los demás Hard Links.
- Los Hard Links no pueden referenciar directorios.

Los Soft Links, por su parte, son archivos independientes que simplemente contienen la ruta a otro archivo o directorio. En su funcionamiento se parecen a los accesos directos en sistemas Windows. Los Soft Links ofrecen más flexibilidad:

- Pueden crearse a través de fronteras de sistema de archivos.
- Pueden referenciar directorios.
- Si se borra el archivo de destino, el Soft Link queda invalidado («dangling link»).

En los sistemas Unix, la creación de enlaces se realiza mediante el comando `ln`. Un Hard Link se crea con `ln datei1 linkdateiname1`, mientras que un Soft Link se genera con `ln -s datei1 linkdateiname1`.

El uso de enlaces ofrece varias ventajas:

- Uso eficiente del almacenamiento, ya que es posible tener varias referencias a los mismos datos.
- Flexibilidad en la organización de archivos y directorios.
- Posibilidad de hacer archivos disponibles en varios puntos del sistema de archivos sin duplicarlos.

:::quiz{src="05-06-geteilte-dateien.quiz.json"}:::