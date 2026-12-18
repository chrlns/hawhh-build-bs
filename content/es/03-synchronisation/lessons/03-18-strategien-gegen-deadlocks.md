---
title: Estrategias contra los interbloqueos
chapter: 03-synchronisation
lesson: 03-18-strategien-gegen-deadlocks
order: 18
machine_translated: true
---
### Estrategias contra los interbloqueos

Hay cuatro estrategias principales para tratar los interbloqueos.

#### Prevención de interbloqueos

Esta estrategia se propone hacer estructuralmente imposible al menos una de las cuatro condiciones necesarias para los interbloqueos:

- **Anulación de la exclusión mutua:** Esto a menudo no es posible, ya que muchos recursos requieren acceso exclusivo.
- **Prevención del «Hold and Wait»:** Los procesos deben solicitar todos los recursos necesarios de una sola vez. Esto puede llevar a un uso ineficiente de los recursos.
- **Introducción del desalojo:** Los recursos pueden ser arrebatados forzadamente a los procesos. Esto no es viable para muchos tipos de recursos.
- **Evitación de la espera circular:** Los recursos se solicitan en un orden fijo. Esto puede limitar la flexibilidad del sistema, pero a menudo es la única opción viable al programar.

#### Evitación de interbloqueos

Con esta estrategia el sistema se supervisa continuamente para asegurar que nunca entre en un estado inseguro que pueda conducir a un interbloqueo. Un algoritmo conocido para ello es el algoritmo del banquero de Dijkstra:

- El algoritmo comprueba en cada solicitud de recurso si la asignación llevaría a un estado inseguro.
- Un estado se considera seguro si existe un orden en el que todos los procesos pueden satisfacer sus solicitudes máximas de recursos y terminar.
- Los recursos solo se asignan si el estado resultante es seguro.

Sin embargo, el algoritmo del banquero requiere conocimiento previo de las solicitudes máximas de recursos de todos los procesos, lo que en la práctica a menudo no está disponible.

#### Detección y recuperación de interbloqueos

Esta estrategia permite que se produzcan interbloqueos, pero intenta detectarlos y resolverlos:

- **Detección:** El sistema se analiza periódicamente o cuando se sospecha un interbloqueo, a menudo con ayuda de grafos de asignación de recursos o variantes del algoritmo del banquero.
- **Recuperación:** Tras detectar un interbloqueo pueden adoptarse diversas medidas:
  - Terminar uno o varios de los procesos implicados
  - Arrebatar recursos forzadamente
  - Rollback de procesos a un estado anterior seguro

#### Heurísticas del sistema operativo

En la práctica, muchos sistemas operativos emplean enfoques heurísticos para evitar los interbloqueos o minimizar sus efectos:

- Limitación temporal de las asignaciones de recursos
- Priorización de procesos
- Uso de gestores de recursos (p. ej., spooling para impresoras)
- Comprobación regular y terminación de procesos bloqueados durante mucho tiempo

Estas heurísticas no ofrecen garantía contra los interbloqueos, pero pueden ser eficaces en muchos escenarios prácticos.

En resumen, la elección de la estrategia contra los interbloqueos depende de los requisitos y las características específicas del sistema. Mientras que en sistemas críticos para la seguridad pueden preferirse la prevención y la evitación de interbloqueos, en muchas aplicaciones generales los enfoques heurísticos suelen ser más prácticos debido a su flexibilidad y a su menor overhead.

:::quiz{src="03-18-strategien-gegen-deadlocks.quiz.json"}:::