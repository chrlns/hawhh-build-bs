---
title: fsck - Funcionamiento y algoritmos
chapter: 05-dateisysteme
lesson: 05-10-fsck-funktionsweise-und-algorithmen
order: 10
machine_translated: true
---
### fsck - Funcionamiento y algoritmos

La herramienta Unix «fsck» (File System Consistency Check) es un ejemplo especialmente maduro de herramienta de comprobación de consistencia. Su funcionamiento se puede dividir en varias fases:

1. Comprobación del superblock: primero se comprueba la validez y la consistencia del superblock. En caso de errores graves, fsck puede recurrir a una copia de seguridad del superblock.

2. Bloques libres e I-nodes: fsck crea dos tablas separadas: una para los bloques utilizados, basándose en la información de los I-nodes, y otra para los bloques libres, a partir de la lista de libres actual. Cada bloque debería aparecer exactamente una vez en una de las dos tablas.

3. Estructura de directorios: se recorre la jerarquía de directorios para asegurarse de que todas las entradas de directorio son válidas y referencian I-nodes existentes.

4. Contadores de enlaces: se comprueba el número de hardlinks de cada archivo y se compara con el valor almacenado en el I-node.

5. Bloques de datos: se asegura que todos los bloques de datos asignados a archivos estén marcados como ocupados y no aparezcan en la lista de libres.

Al realizar estas comprobaciones pueden aparecer varias inconsistencias:

- Bloques faltantes: si un bloque no está marcado ni como ocupado ni como libre, fsck lo añade a la lista de libres o crea un nuevo archivo en el directorio «Lost+Found».
- Bloques duplicados en la lista de libres: fsck limpia la lista de libres eliminando los duplicados.
- Bloques asignados a varios archivos: en este caso, fsck copia el contenido a un nuevo bloque libre y ajusta correspondientemente uno de los I-nodes afectados.

Es importante tener en cuenta que fsck y herramientas similares pueden corregir muchas inconsistencias, pero no ofrecen garantía de la recuperación completa de todos los datos. En algunos casos los datos pueden perderse de forma irrecuperable, en particular si se han dañado estructuras críticas del sistema de archivos.

Los sistemas de archivos como ext4 o ZFS implementan técnicas adicionales como el journaling o el Copy-on-Write para reducir la probabilidad de inconsistencias y acelerar la recuperación. Los sistemas de archivos con journaling registran los cambios antes de que se ejecuten realmente, lo que permite una recuperación más rápida tras un bloqueo del sistema.

:::quiz{src="05-10-fsck-funktionsweise-und-algorithmen.quiz.json"}:::