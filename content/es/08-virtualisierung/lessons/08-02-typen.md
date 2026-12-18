---
title: Tipos de virtualización
chapter: 08-virtualisierung
lesson: 08-02-typen
order: 2
machine_translated: true
---
### Hipervisor de tipo 0

Un hipervisor de tipo 0 es una implementación basada en hardware que está incrustada directamente en el firmware y que no se realiza como software. Este tipo de hipervisor permite dividir un sistema en varios sistemas virtuales con CPU dedicadas, memoria de trabajo separada y dispositivos de E/S propios.

### Hipervisor de tipo 1

Un hipervisor de tipo 1 se ejecuta directamente sobre el hardware en modo kernel e implementa sus propios controladores de dispositivos. Ofrece planificación de CPU, gestión de memoria y gestión de E/S, y permite la ejecución de varios sistemas operativos invitados, que no notan que están virtualizados.

### Hipervisor de tipo 2

Un hipervisor de tipo 2 se ejecuta como proceso de aplicación sobre el sistema operativo anfitrión. Tanto el sistema operativo anfitrión como el invitado no saben que se está produciendo virtualización. Este tipo de hipervisor tiende a tener un rendimiento global peor en comparación con los hipervisores de tipo 0 o de tipo 1, y necesita privilegios administrativos para utilizar funciones de asistencia del hardware.

:::image{src="../media/vmm-typen.svg" alt="Comparación de la pila: tipo 1 (bare metal) con el hipervisor directamente sobre el hardware, tipo 2 (alojado) con el hipervisor como aplicación por encima del sistema operativo anfitrión" caption="Comparación de hipervisores de tipo 1 (bare metal) y de tipo 2 (alojado)"}:::

### Paravirtualización

La paravirtualización presenta a los sistemas operativos invitados un sistema de hardware similar, pero no idéntico. Los sistemas operativos invitados deben adaptarse específicamente para funcionar sobre hardware virtual. Este método utiliza abstracciones de dispositivos sencillas y eficientes y búferes de memoria compartidos entre el invitado y el VMM.

### Programación en entornos virtuales (Programming-Environment Virtualization)

Los lenguajes de programación como Java se diseñan de modo que se ejecuten en un entorno virtual a medida. La Java Virtual Machine (JVM) ofrece métodos específicos para la gestión de seguridad y de memoria, y permite la ejecución de programas independiente de la plataforma.

### Emulación

La emulación es un método para ejecutar programas en una arquitectura de hardware distinta de la prevista originalmente. Cada instrucción del sistema invitado se traduce al lenguaje del hardware de destino. Este método es lento y puede ser aproximadamente 10 veces más lento que la ejecución nativa.

### Contenedores de aplicaciones (Application Container)

Los contenedores son un método para aislar aplicaciones dentro de un sistema anfitrión. Son más ligeros que otros métodos de virtualización y necesitan menos recursos del sistema. Los contenedores pueden iniciarse y detenerse rápidamente, de forma parecida a los procesos. Algunos ejemplos son FreeBSD Jails, Solaris Zones y Linux LXC.

Soluciones de contenedores similares y aún más ligeras como Docker o Podman utilizan métodos de virtualización parecidos y permiten, por ejemplo, aislar de forma eficaz del sistema anfitrión servicios de red como servidores web.

:::quiz{src="08-02-typen.quiz.json"}:::