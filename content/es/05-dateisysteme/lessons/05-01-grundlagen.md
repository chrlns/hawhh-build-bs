---
title: Fundamentos
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
machine_translated: true
---
## Visión general

Los sistemas de archivos constituyen la interfaz entre la concepción abstracta de los datos en los programas de aplicación y el almacenamiento físico en soportes de datos. Permiten la organización eficiente, el almacenamiento y el acceso a los datos y, al mismo tiempo, ocultan al usuario y a las aplicaciones la complejidad de las estructuras de hardware subyacentes.

En este capítulo examinaremos en detalle los conceptos fundamentales y las técnicas de implementación de los sistemas de archivos. Comenzaremos con el estudio de los elementos básicos —los archivos y los directorios— y de las operaciones que pueden realizarse sobre ellos. A continuación nos dedicaremos a los distintos métodos para organizar datos en soportes de almacenamiento, incluidos los conceptos de asignación continua, listas encadenadas y estructuras basadas en índices como los I-nodes.

El foco especial se pone en la implementación de sistemas de archivos (sencillos), en los que examinamos principios y propiedades fundamentales, por ejemplo el layout de sistemas de archivos típicos, la importancia del tamaño de bloque y el papel del Master Boot Record y de las particiones.

Para ilustrar los conceptos teóricos, examinaremos en detalle dos ejemplos concretos de sistemas de archivos: el sistema de archivos UNIX-V7, de gran relevancia histórica, y el sistema de archivos Linux ext2, algo más moderno (aunque por ahora también antiguo). Estos ejemplos nos ayudarán a comprender la aplicación práctica de los principios discutidos.

Finalmente, nos ocuparemos de la cuestión de la fiabilidad de los sistemas de archivos. Examinaremos métodos de comprobación y recuperación de la consistencia, en particular la herramienta fsck, y discutiremos cómo lidian los sistemas de archivos con posibles inconsistencias que pueden surgir debidas a bloqueos del sistema o fallos de hardware.

### Archivos y directorios

Los sistemas de archivos forman la base del almacenamiento persistente de datos en los sistemas operativos modernos. Organizan la información en forma de archivos, que pueden considerarse unidades lógicas de datos. Los archivos sirven tanto como fuente de datos para las aplicaciones como como almacenamiento a largo plazo de datos de aplicación. Para posibilitar una gestión eficiente, los archivos se organizan en directorios, que forman una estructura jerárquica.

Un directorio, también denominado «directory» o carpeta, cumple varias funciones importantes. Establece una correspondencia entre los nombres de archivo y los archivos correspondientes y contiene una lista de todos los nombres de archivo junto con su información administrativa asociada. Esta información incluye típicamente los atributos tamaño, fecha de almacenamiento, estado, en ocasiones el tipo de archivo, así como derechos de propiedad y de acceso. Los directorios en sí también son archivos especiales que en la mayoría de los sistemas de archivos forman parte de una estructura de árbol jerárquica.

La denominación de los archivos sigue en general un esquema en el que un nombre de archivo consta de un nombre y una extensión, aunque esto no es estrictamente necesario. Para identificar con mayor precisión el tipo de archivo se suelen emplear MIME types. Los archivos pueden ser de distintos tipos, siendo la forma más básica un flujo de bytes.

En los sistemas operativos UNIX, los archivos de dispositivo especiales también son una forma habitual de hacer disponible hardware en modo usuario; por ejemplo, soportes de datos como discos duros también son accesibles como *un* archivo. En el capítulo [Entrada/salida](../../pages/06-eingabeausgabe/06-01-io-hardware.html) se profundiza en este aspecto.

:::quiz{src="05-01-grundlagen.quiz.json"}:::