---
title: El problema de los filósofos
chapter: 03-synchronisation
lesson: 03-02-das-philosophenproblem
order: 2
machine_translated: true
---
### El problema de los filósofos

El problema de los filósofos, formulado por primera vez por Edsger Dijkstra, es un ejemplo clásico de los problemas de sincronización en la informática. Ilustra los retos de la asignación de recursos y de la evitación de interbloqueos (deadlocks).

El problema describe una situación en la que $n$ filósofos están sentados alrededor de una mesa redonda. Cada filósofo tiene delante un plato de espaguetis y un tenedor entre él y su vecino. Para poder comer, un filósofo necesita dos tenedores. Los filósofos alternan entre pensar y comer, y para comer deben recoger ambos tenedores vecinos.

El reto consiste en desarrollar un algoritmo que permita a todos los filósofos comer por turnos sin que surjan problemas (p. ej., que todos cogen a la vez el tenedor derecho y esperan el izquierdo) ni que algunos filósofos individuales se mueran de hambre (es decir, que nunca tengan la oportunidad de comer).

*[en progreso]*

### Requisitos de las soluciones para la exclusión mutua

Las soluciones eficaces para la exclusión mutua deben cumplir los siguientes criterios:

1. *Exclusión mutua*: No debe haber en ningún momento más de un proceso dentro de la sección crítica.
2. *Progreso*: Los procesos fuera de la sección crítica no deben impedir que otros procesos entren en la sección crítica.
3. *Espera acotada*: Ningún proceso debe tener que esperar indefinidamente para entrar en la sección crítica.
4. *Rendimiento*: La solución no debería deteriorar el rendimiento del sistema de forma excesiva.
5. *Equidad*: Todos los procesos deberían tener las mismas posibilidades de entrar en la sección crítica.
6. *Escalabilidad*: La solución debería funcionar de manera eficiente también con un gran número de procesos.