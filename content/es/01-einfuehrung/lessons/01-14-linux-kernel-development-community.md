---
title: Comunidad de desarrollo del núcleo de Linux
chapter: 01-einfuehrung
lesson: 01-14-linux-kernel-development-community
order: 14
machine_translated: true
---
### Comunidad de desarrollo del núcleo de Linux

Uno de los aspectos más notables de Linux en aquella época es su comunidad de desarrollo. El proceso abierto de desarrollo del núcleo de Linux es un ejemplo paradigmático de desarrollo exitoso de código abierto y de colaboración distribuida, y en conjunto impulsó a la comunidad de código abierto. También el sistema de gestión de versiones Git surgió inicialmente para el desarrollo del núcleo de Linux (Linus Torvalds también tuvo aquí sus dedos en el juego).

Las fuentes actuales de Linux están disponibles en [https://www.kernel.org](https://www.kernel.org) y la comunicación de la comunidad se realiza principalmente a través de la Linux Kernel Mailing List (lkml). La base de código está dividida en subsistemas, y cada subsistema tiene su propio mantenedor. Esta estructura está organizada jerárquicamente, con Linus Torvalds a la cabeza como instancia decisiva final para los cambios en el núcleo.

Esta combinación de capacidad técnica y desarrollo comunitario convierte a Linux en un interesante objeto de estudio para cualquiera que se ocupe de sistemas operativos. Encarna muchos de los principios y conceptos que aquí discutiremos y, al mismo tiempo, ofrece una visión práctica de los desafíos y las soluciones del desarrollo moderno de sistemas operativos. Para nosotros, motivo de sobra para recurrir una y otra vez a Linux como ejemplo práctico a lo largo del documento.

:::info{title="¿Qué lenguaje de programación?"}
La pregunta de en qué lenguaje de programación se crean los núcleos de sistemas operativos puede responderse bastante rápido: casi siempre C, con algo de ensamblador.

Existen sistemas operativos experimentales que, por ejemplo, intentan integrar Java en el núcleo, aunque aquí la utilidad práctica es dudosa. Más interesantes son los enfoques que utilizan el relativamente nuevo lenguaje de programación Rust, que es bastante compatible con los módulos en C. Linus Torvalds ha anunciado que aceptará código Rust en el núcleo de Linux.

Cabe sospechar que Rust, a largo plazo, sustituirá al lenguaje C como lenguaje principal para el desarrollo de sistemas.
:::

:::quiz{src="01-14-linux-kernel-development-community.quiz.json"}:::