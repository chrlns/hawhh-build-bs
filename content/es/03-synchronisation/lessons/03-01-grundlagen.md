---
title: Introducción y fundamentos
chapter: 03-synchronisation
lesson: 03-01-grundlagen
order: 1
machine_translated: true
---
## Descripción general

En los sistemas operativos modernos se ejecutan muchos procesos al mismo tiempo y compiten por recursos comunes. Esta concurrencia trae consigo retos considerables: ¿cómo puede regularse el acceso a los recursos compartidos? ¿Cómo se pueden evitar los problemas que pueden surgir del acceso simultáneo? ¿Y qué hay que hacer cuando, a pesar de todo, se producen conflictos?

Este capítulo se ocupa de los conceptos y mecanismos fundamentales para la sincronización de procesos e hilos, así como del problema de los interbloqueos (deadlocks). Comenzamos con una introducción a la problemática y examinamos conceptos básicos como las secciones críticas y las condiciones de carrera (race conditions). A continuación estudiamos diversos enfoques de solución, desde técnicas sencillas como la espera activa hasta conceptos más avanzados como los semáforos, las barreras y los monitores.

Se pone especial atención en la aplicación práctica de estos conceptos en sistemas operativos reales. Examinaremos tanto los mecanismos de sincronización de los sistemas basados en UNIX como los de Windows. Además, entraremos en implementaciones específicas como señales, pipes, memoria compartida (shared memory) y colas de mensajes (message queues).

Por último, nos dedicaremos al tema de los interbloqueos. Investigaremos cómo se producen los interbloqueos, qué condiciones deben cumplirse para que se den y qué estrategias existen para impedirlos, evitarlos o resolverlos.

En los sistemas operativos modernos, la gestión de procesos e hilos concurrentes constituye un reto central. La necesidad de sincronización surge del hecho de que varios procesos o hilos compiten al mismo tiempo por recursos comunes o deben cooperar de manera coordinada. Esto da lugar a escenarios complejos en los que hay que asegurar el orden correcto de las operaciones y el acceso exclusivo a los datos compartidos.

Los principales problemas que abordan los mecanismos de sincronización son:

- Exclusión mutua (mutual exclusion): garantizar que solo un proceso o hilo acceda a un recurso común en un momento dado.
- Control del flujo en caso de dependencias: asegurar que ciertas operaciones se ejecuten en un orden predeterminado.
- Comunicación entre procesos: permitir el intercambio controlado de datos entre procesos o hilos.

El reto consiste en resolver estos problemas de manera eficiente sin deteriorar el rendimiento del sistema ni provocar efectos secundarios no deseados como interbloqueos (deadlocks) o livelocks.

### Secciones críticas

Una sección crítica (critical section) es un área de código en la que un proceso o hilo accede a recursos compartidos. Para mantener la integridad de los datos y evitar inconsistencias, debe garantizarse que en todo momento se encuentre como máximo un proceso dentro de una sección crítica.

:::image{src="../media/kritischer-abschnitt.svg" alt="Tres procesos acceden a una sección crítica a través de un punto de sincronización" caption="Sección crítica: la sincronización se asegura de que solo un proceso acceda a la vez"}:::

:::quiz{src="03-01-grundlagen.quiz.json"}:::