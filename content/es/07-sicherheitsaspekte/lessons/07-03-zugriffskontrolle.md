---
title: Control de acceso y gestión de recursos
chapter: 07-sicherheitsaspekte
lesson: 07-03-zugriffskontrolle
order: 3
machine_translated: true
---
El control eficaz del acceso a los recursos y su gestión son aspectos fundamentales de la seguridad del sistema operativo. En esta sección se tratan tres conceptos centrales: los dominios de protección, las listas de control de acceso y las Capabilities. Estos mecanismos constituyen la base para la implementación de políticas de seguridad en los sistemas operativos modernos.

### Dominios de protección

Los dominios de protección representan un concepto para estructurar y controlar los derechos de acceso en los sistemas operativos. Un dominio puede definirse como un conjunto de pares (objeto, derechos), donde cada par especifica un objeto específico y un subconjunto de operaciones que se permite ejecutar sobre dicho objeto.

En la práctica, a menudo se configura un dominio de protección propio para cada usuario, que determina qué acciones puede ejecutar ese usuario. Una característica esencial de los dominios de protección es que un proceso se ejecuta siempre dentro de un dominio de protección determinado. Esto permite un control granular de los derechos de acceso a nivel de sistema.

Un ejemplo ilustrativo de la implementación de dominios de protección se encuentra en los sistemas basados en UNIX (incluido Linux). Aquí un dominio se define mediante la combinación de User ID (UID) y Group ID (GID). Durante el proceso de inicio de sesión, estos IDs se asignan al usuario o a la shell del usuario. Los procesos heredan estos valores, que después se utilizan para verificar los derechos de acceso.

El uso de dominios de protección permite a los sistemas operativos aplicar el principio del mínimo privilegio (Principle of Least Privilege). Este principio establece que cada proceso debería estar provisto únicamente de los derechos mínimos necesarios para cumplir sus tareas. De este modo se reduce considerablemente el posible alcance del daño en caso de compromiso.

### Listas de control de acceso (Access Control Lists)

Las listas de control de acceso (ACL) constituyen un mecanismo flexible para implementar controles de acceso de grano fino. Con este enfoque se lleva, para cada objeto que deba protegerse, una lista que determina qué sujetos (procesos o usuarios con acceso) tienen qué derechos sobre el objeto.

Una ventaja esencial de las ACL radica en su flexibilidad. Permiten definir derechos de acceso muy específicos, que pueden ir más allá de los clásicos derechos de lectura, escritura y ejecución (RWX). Esto permite ajustar con precisión los derechos de acceso a las exigencias de sistemas y aplicaciones complejos.

Además, las ACL admiten el concepto de control de acceso basado en roles (Role-Based Access Control, RBAC). Aquí los derechos de acceso pueden asignarse no solo a usuarios individuales, sino también a grupos o roles. Esto simplifica enormemente la gestión de los derechos de acceso en organizaciones grandes, ya que se pueden asignar roles a los usuarios en lugar de tener que definir derechos individuales para cada usuario y cada objeto.

*[en progreso]*

Pese a su flexibilidad, las ACL también tienen desventajas. La gestión de las ACL puede volverse compleja con un gran número de objetos y usuarios. Además, la verificación de los derechos de acceso con ACL extensas puede provocar pérdidas de rendimiento, ya que para cada acceso la lista correspondiente debe recorrerse por completo.