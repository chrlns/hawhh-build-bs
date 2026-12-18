---
title: Ejercicios y tareas
chapter: 03-synchronisation
lesson: 03-19-uebungen
order: 19
machine_translated: true
---
Ejercicios y tareas sobre el tema de la sincronización:

1. ¿Qué se entiende por sección crítica?
2. Enuncie los seis criterios que deben cumplir las soluciones para la exclusión mutua.
3. Explique la diferencia entre un semáforo y un mutex.
4. ¿Cuáles son las operaciones básicas de un semáforo?

5. Exponga el concepto de spinlock y discuta sus ventajas e inconvenientes.
6. Describa el funcionamiento de la instrucción TestAndSet y su importancia para la sincronización.
7. ¿Cómo funciona un monitor y qué ventajas ofrece frente a los semáforos?
8. Explique la diferencia entre envío bloqueante y envío no bloqueante en el paso de mensajes.
9. ¿Cuál es la diferencia entre direccionamiento directo e indirecto en el paso de mensajes?

10. Implemente en pseudocódigo una solución para el problema del productor-consumidor con semáforos.
11. Explique el funcionamiento de las barreras e implemente una barrera con mutex en pseudocódigo.
12. Compare los mecanismos de sincronización en UNIX y Windows. ¿Qué puntos comunes y diferencias hay?
13. Exponga las cuatro condiciones necesarias para un interbloqueo y dé un ejemplo de cada condición.
14. Describa el algoritmo del banquero para la evitación de interbloqueos y discuta su aplicabilidad práctica.

15. Diseñe una solución para el problema de los filósofos utilizando monitores en Java. Explique cómo su solución impide los interbloqueos.
16. Implemente una clase de semáforo propia en Java utilizando primitivas de sincronización de nivel más bajo (p. ej., `wait()` y `notify()`).
17. Compare las distintas estrategias de tratamiento de interbloqueos (prevención, evitación, detección y recuperación) en cuanto a sus ventajas e inconvenientes en sistemas reales.
18. Diseñe un protocolo para la sincronización distribuida en una red de ordenadores que evite los interbloqueos y maneje de forma eficiente la latencia de red y los fallos.
19. Analice las implicaciones de los distintos mecanismos de sincronización en el rendimiento y la escalabilidad de los sistemas multinúcleo. Proponga optimizaciones para escenarios de sincronización frecuentes.

:::quiz{src="03-19-uebungen.quiz.json"}:::