---
title: Operaciones de archivo y operaciones de directorio
chapter: 05-dateisysteme
lesson: 05-02-dateioperationen-und-verzeichnisoperationen
order: 2
machine_translated: true
---
### Operaciones de archivo y operaciones de directorio

Los sistemas operativos ponen a disposición una serie de operaciones para interactuar con archivos y directorios.

Entre las operaciones básicas de archivo se encuentran crear (`create`), borrar (`remove`), abrir (`open`), cerrar (`close`), leer (`read`), escribir (`write`), añadir al final (`append`) y fijar la posición de lectura/escritura (`seek`). Además, se pueden leer y fijar atributos, renombrar archivos y crear referencias simbólicas o directas (enlaces). Estas operaciones están disponibles típicamente como llamadas al sistema.

Los sistemas compatibles con POSIX ofrecen funciones estandarizadas como `open()`, `close()`, `read()`, `write()` y `fcntl()`. Estas funciones trabajan típicamente de forma síncrona (bloqueante), aunque en implementaciones avanzadas también pueden ejecutarse de forma asíncrona.

Una forma especial de acceso a archivos son los Memory Mapped Files (archivos mapeados en memoria), en los que los archivos se mapean directamente en la memoria virtual, lo que permite un acceso paralelo y de acceso aleatorio de varios procesos. Además, de este modo pueden abrirse y editarse archivos muy grandes que de otro modo no cabrían en la memoria de trabajo.

Las operaciones de directorio incluyen crear (`mkdir`), borrar (`rmdir`), abrir (`opendir`), cerrar (`closedir`) y leer (`readdir`) directorios. Estas operaciones especiales complementan las operaciones generales de archivo, ya que los directorios en última instancia también pueden considerarse archivos especiales.

:::quiz{src="05-02-dateioperationen-und-verzeichnisoperationen.quiz.json"}:::