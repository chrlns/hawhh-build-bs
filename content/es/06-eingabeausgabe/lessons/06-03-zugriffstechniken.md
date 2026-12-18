---
title: Técnicas de acceso
chapter: 06-eingabeausgabe
lesson: 06-03-zugriffstechniken
order: 3
machine_translated: true
---
### Técnicas de acceso

Para el acceso a los dispositivos de E/S y a sus controladores existen diversas técnicas, que difieren en su eficiencia y complejidad. Los tres métodos principales son el acceso basado en puertos, el Memory-Mapped I/O y el Direct Memory Access (DMA).

#### Acceso basado en puertos

En el acceso basado en puertos, también conocido como Programmed I/O, la CPU utiliza instrucciones especiales para acceder a los registros del controlador. Este método emplea un espacio de direcciones de E/S separado, distinto del espacio de direcciones de la memoria principal. Las instrucciones típicas son `in` para leer y `out` para escribir datos.

Un ejemplo en ensamblador x86 podría verse así:

```
mov ecx, 4
loop: jz end
  in eax, 0x10  # Lese 32 Bit von Port 16 (0x10)
  mov [ebx], eax
  add ebx, 1
  sub ecx, 1
  jmp loop
end:
```

Este código lee 12 bytes (4 x 32 bits) de un puerto de E/S. El acceso basado en puertos es relativamente sencillo de implementar, pero requiere mucho trabajo de la CPU.

#### Memory-Mapped I/O

En Memory-Mapped I/O, los registros y la memoria del controlador se mapean en el espacio de direcciones de la memoria virtual. Esto permite acceder a los dispositivos de E/S con las mismas instrucciones que se usan también para los accesos normales a memoria. La ventaja reside en el tratamiento unificado de las operaciones de memoria y de E/S, lo que simplifica la programación y potencialmente mejora el rendimiento.

Precisamente los dispositivos que disponen de sus propias áreas de memoria, p. ej. las tarjetas gráficas con su memoria de vídeo, se dirigen mediante MMIO.

#### Direct Memory Access (DMA)

DMA es una técnica avanzada que permite transferir grandes volúmenes de datos directamente entre los dispositivos de E/S y la memoria principal, sin ocupar la CPU para cada transferencia de datos. Con este método, el sistema operativo entrega al controlador DMA la dirección inicial y el tamaño del área de memoria principal en cuestión. A continuación, el controlador DMA controla por sí solo la transferencia de datos entre el controlador del dispositivo y la memoria principal.

Al finalizar la operación, el controlador DMA informa al sistema operativo, mediante una interrupción, del fin de la transferencia. DMA resulta especialmente eficiente para transferir grandes volúmenes de datos, ya que alivia la carga de la CPU y permite el procesamiento en paralelo.

La elección de la técnica de acceso adecuada depende de diversos factores, como el tipo de dispositivo, la velocidad de transferencia necesaria y la arquitectura del sistema. Los sistemas operativos modernos suelen implementar una combinación de estas técnicas para optimizar la eficiencia de las operaciones de E/S y aprovechar al máximo los recursos del sistema.

:::quiz{src="06-03-zugriffstechniken.quiz.json"}:::