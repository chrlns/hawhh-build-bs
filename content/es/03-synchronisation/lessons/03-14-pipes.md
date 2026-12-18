---
title: Pipes
chapter: 03-synchronisation
lesson: 03-14-pipes
order: 14
machine_translated: true
---
### Pipes

Los pipes son un mecanismo clásico de UNIX para la comunicación entre procesos, que permite un flujo de datos unidireccional entre procesos. Funcionan según el principio FIFO (First In, First Out) y ofrecen un método sencillo pero eficaz para el intercambio de datos.

Los pipes tienen una capacidad fija (búfer interno), de al menos 512 bytes (según el estándar POSIX), normalmente un múltiplo del tamaño de página. Linux utiliza por defecto 16 páginas como búfer (ver `PIPE_DEF_BUFFERS` en `include/linux/pipe_fs_i.h`), es decir, según el tamaño de página, por ejemplo 64 KiB. El tamaño se puede consultar y modificar con la función `fcntl`.

Admiten operaciones bloqueantes de lectura y escritura. UNIX garantiza en ese caso la exclusión mutua al acceder a los pipes.

Hay dos tipos de pipes en UNIX:

1. Pipes sin nombre: Estos solo pueden utilizarse entre procesos relacionados y se crean con la llamada al sistema «pipe».
2. Pipes con nombre (FIFO): Estos permiten la comunicación entre procesos no relacionados y son visibles en el sistema de archivos.

El funcionamiento de los pipes se puede describir como sigue:

- Un proceso que escribe se ejecuta de inmediato si aún queda espacio suficiente en el pipe. En caso contrario, queda bloqueado.
- Un proceso que lee queda bloqueado si quiere leer más bytes de los que hay actualmente en el pipe.

Los pipes son especialmente útiles para implementar canalizaciones (pipelines) en scripts de shell y para formas sencillas de comunicación entre procesos en sistemas UNIX.

**Pipes en Java**

En Java los pipes se implementan mediante las clases `PipedInputStream` y `PipedOutputStream`. Estas ofrecen una forma sencilla de comunicación unidireccional entre hilos dentro de un mismo proceso.

Ejemplo de uso de pipes en Java:

```java
PipedOutputStream pout = new PipedOutputStream();
PipedInputStream pin = new PipedInputStream(pout);

// Schreiben in die Pipe
pout.write(data);

// Lesen aus der Pipe
int byteData = pin.read();
```

Los pipes en Java son bloqueantes: `write()` bloquea cuando el pipe está lleno y `read()` bloquea cuando el pipe está vacío. Esto corresponde al comportamiento de un búfer limitado en el problema del productor-consumidor.

El paso de mensajes, en particular en forma de pipes, ofrece una forma flexible y eficiente de comunicación entre procesos, que puede utilizarse tanto en sistemas locales como distribuidos.

:::quiz{src="03-14-pipes.quiz.json"}:::