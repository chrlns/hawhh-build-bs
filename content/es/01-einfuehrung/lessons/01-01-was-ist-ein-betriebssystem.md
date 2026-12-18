---
title: ¿Qué es un sistema operativo?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
machine_translated: true
---
## Resumen

Los sistemas operativos forman el fundamento de los sistemas informáticos modernos y, por ello, desempeñan un papel central en la tecnología de la información. Funcionan como intermediarios a menudo invisibles, como interfaz entre el hardware de un ordenador y los programas de aplicación que se ejecutan sobre él. En este capítulo introductorio exploraremos los conceptos, las funciones y las estructuras fundamentales de los sistemas operativos, en particular de los núcleos (kernel) de los sistemas operativos.

Comenzamos con una reflexión sobre la pregunta *¿Qué es un sistema operativo?*, para desarrollar una comprensión de las tareas y de la importancia de este software complejo. A continuación echaremos un vistazo a la ciertamente fascinante historia de los sistemas operativos, estrechamente vinculada al desarrollo de la tecnología informática.

También conoceremos diversas estructuras (o arquitecturas) de núcleos de sistemas operativos, desde sistemas monolíticos hasta micro núcleos.

Para finalizar, en este capítulo nos ocuparemos de los fundamentos de Linux, uno de los núcleos de sistemas operativos más importantes y extendidos de la actualidad. Esto no solo profundizará nuestra comprensión de la aplicación práctica de los conceptos de los sistemas operativos, sino que también sentará una base para las tareas de las prácticas.

A lo largo de este documento nos ocuparemos de los conceptos fundamentales que subyacen a todos los sistemas operativos modernos. Entre ellos se incluyen temas como la gestión de procesos, la gestión de memoria, los sistemas de archivos, los aspectos de seguridad y la virtualización.

:::info{title="Notas sobre la implementación de sistemas operativos"}
Este documento no es una guía de implementación para un nuevo sistema operativo. Aun así, sin duda resulta interesante echar un vistazo bajo el capó de los sistemas operativos. Lo haremos a lo largo del documento, en el sentido literal de estos cuadros de texto, cuando sea temáticamente apropiado.
:::

:::try{title="Notas sobre la práctica"}
A lo largo del documento hay, en un lugar o otro, cosas prácticas que se pueden probar directamente. Esto lo presento en estos cuadros de texto.

Cuando se indican comandos de shell, preste atención al primer carácter:
`# Dies ist ein Befehl, der root-Rechte erfordert` y
`$ dies ist ein Befehl, der nur normale Benutzerrechte erfordert`.
:::

Presumiblemente, toda persona que ha utilizado un dispositivo técnico no trivial ha tenido alguna vez contacto con un sistema operativo e incluso, posiblemente, cierta idea de lo que es. Motivo de sobra para examinar de cerca una definición y los ámbitos de tareas de los sistemas operativos.

### Definición y tareas

Un sistema operativo es un software complejo que funciona como interfaz entre el hardware de un ordenador y los programas de aplicación (Tanenbaum/Woodhull 2006, p. 4 y ss.; Tanenbaum 1995, p. 5 y ss.). La complejidad no es una condición necesaria para un sistema operativo, sino que resulta de las tareas centrales que debe cumplir:

- Inicialización y gestión u organización de los recursos de hardware
- Proporcionar una interfaz unificada para los programas de aplicación
- Coordinación de procesos (aplicaciones) en ejecución simultánea
- Garantía de la seguridad del sistema y de la protección de datos

El sistema operativo constituye así la capa de software básica que hace posible el funcionamiento de un ordenador y controla la ejecución de aplicaciones y tareas.

:::quiz{src="01-01-was-ist-ein-betriebssystem.quiz.json"}:::