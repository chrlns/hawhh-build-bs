---
title: Procesos y gestión de procesos
chapter: 01-einfuehrung
lesson: 01-08-prozesse-und-prozessmanagement
order: 8
machine_translated: true
---
### Procesos y gestión de procesos

Los procesos son unidades de ejecución en un sistema operativo. Un *proceso* es esencialmente un programa cargado en memoria y ejecutable. Cada proceso tiene su propio espacio de direcciones y puede lanzar otros procesos, lo que da lugar a una estructura en forma de árbol de procesos.

La *gestión de procesos* es una de las tareas principales del sistema operativo. Abarca la creación, la planificación y la finalización de procesos, así como la asignación de recursos. Los procesos pueden comunicarse con el núcleo mediante llamadas al sistema e interactuar entre sí a través de diversos mecanismos de comunicación entre procesos (IPC).

Un aspecto importante de la gestión de procesos es la *planificación* (scheduling), en la que se decide qué proceso recibe tiempo de CPU y cuándo. Los sistemas operativos modernos utilizan algoritmos de planificación complejos para garantizar un uso justo y eficiente de los recursos de CPU.

### Sistemas de archivos

Los sistemas de archivos son un concepto central en los sistemas operativos. Organizan y gestionan datos en medios de almacenamiento en forma de archivos y directorios. En sistemas similares a Unix se utiliza el concepto «Todo es un archivo», es decir, incluso los componentes de hardware se representan como archivo (archivo de dispositivo) y en muchos casos también pueden leerse y escribirse como tales.

Los sistemas de archivos utilizan una estructura jerárquica en la que los archivos están organizados en directorios. Cada proceso tiene un directorio de trabajo dentro del árbol de directorios de un sistema de archivos. El directorio de trabajo se puede modificar mediante llamadas al sistema. Los sistemas de archivos ofrecen abstracciones como archivos y directorios, con independencia del hardware subyacente, e implementan control de acceso y mecanismos de seguridad.

Los sistemas operativos modernos a menudo admiten varios tipos de sistemas de archivos, y muchos sistemas operativos poseen un sistema de archivos estándar. Windows, por ejemplo, utiliza NTFS, Linux a menudo ext4 y FreeBSD se apoya en el moderno sistema de archivos ZFS. Muchos sistemas de archivos tienen internamente una estructura similar y utilizan conceptos homogéneos, como, p. ej., el journaling, en el que las operaciones de escritura se escriben primero en una especie de diario (protocolo), para que en caso de corte de corriente la integridad del sistema de archivos pueda restaurarse más rápidamente.

### Llamadas al sistema

Las llamadas al sistema (syscalls) son la interfaz entre los programas de aplicación y el sistema operativo. Permiten el acceso controlado a los recursos del sistema y constituyen una frontera de seguridad crítica entre el modo usuario y el modo kernel.

Las llamadas al sistema típicas incluyen operaciones como la lectura y escritura de archivos, la creación y finalización de procesos, así como la gestión de memoria. POSIX define una interfaz estandarizada de llamadas al sistema en sistemas similares a Unix, mientras que Windows proporciona la API Win32 como interfaz a las funciones de sistema.

:::info{title="Llamadas al sistema"}
La implementación de las llamadas al sistema varía según la arquitectura. Por ejemplo, en las CPU x86/amd64 las llamadas al sistema a menudo se activan mediante instrucciones específicas como `int 0x80` o `syscall`. Estos mecanismos permiten el paso seguro del modo usuario al modo kernel, donde se ejecuta la función de sistema propiamente dicha.
:::

:::quiz{src="01-08-prozesse-und-prozessmanagement.quiz.json"}:::