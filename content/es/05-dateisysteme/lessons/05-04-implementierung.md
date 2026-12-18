---
title: Implementación de sistemas de archivos
chapter: 05-dateisysteme
lesson: 05-04-implementierung
order: 4
machine_translated: true
---
La implementación de sistemas de archivos supone una tarea compleja, en la que la estructura lógica de archivos y directorios debe reflejarse sobre la estructura física de los soportes de datos. Hay que tener en cuenta varios aspectos como eficiencia, fiabilidad y flexibilidad.

### Layout de un sistema de archivos

Un layout típico de sistema de archivos consta de varias componentes dispuestas en el soporte en un orden determinado. Entre los elementos esenciales se encuentran:

- Bloque de arranque (Master Boot Record): contiene el cargador de arranque y información para iniciar el sistema.
- Superblock: almacena metadatos críticos sobre el sistema de archivos, como el tamaño de bloque, el número de bloques y referencias a I-nodes.
- Tabla de I-nodes: una colección de I-nodes que contienen metadatos de archivos individuales.
- Bloques de datos: el área en la que se almacenan los contenidos reales de los archivos.

Esta estructura puede variar según el sistema de archivos concreto.

### Métodos de asignación

La manera en que se organizan los archivos en el soporte tiene una influencia considerable en el rendimiento y la eficiencia del sistema de archivos. Existen varios métodos de asignación, cada uno con sus ventajas e inconvenientes específicos.

#### Asignación continua

En la asignación continua, los bloques de un archivo se almacenan en un área continua del soporte. Este método ofrece en soportes mecánicos accesos secuenciales rápidos, ya que los datos quedan físicamente juntos. Sin embargo, surgen problemas con la fragmentación y con el crecimiento de los archivos, ya que puede que no haya disponible un área continua suficientemente grande.

#### Lista encadenada

La asignación mediante lista encadenada utiliza punteros para conectar entre sí los bloques de un archivo. Cada bloque contiene una referencia al siguiente bloque del archivo. Este método es flexible a la hora de asignar espacio, pero puede provocar pérdidas de rendimiento en accesos aleatorios, ya que hay que recorrer la cadena completa.

#### File Allocation Table (FAT)

La File Allocation Table (FAT) es una evolución de la lista encadenada en la que la información de encadenamiento se almacena en una tabla separada. La FAT contiene una entrada por cada bloque del soporte, que bien referencia al siguiente bloque de un archivo o bien marca el final del archivo. Este método permite accesos más rápidos que la lista encadenada simple, ya que la información de encadenamiento puede mantenerse en la memoria principal.

#### I-nodes

El sistema de I-nodes, que se utiliza en muchos sistemas de archivos basados en Unix, almacena metadatos y referencias de bloque en una estructura de datos separada, el I-node. Un I-node contiene información como el tamaño del archivo, los permisos de acceso y las marcas de tiempo, así como referencias directas e indirectas a los bloques de datos del archivo. Este sistema permite accesos eficientes a archivos de distinto tamaño y admite funciones como los enlaces duros.

:::quiz{src="05-04-implementierung.quiz.json"}:::