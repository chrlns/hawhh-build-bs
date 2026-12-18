---
title: Interbloqueos
chapter: 03-synchronisation
lesson: 03-17-deadlocks
order: 17
machine_translated: true
---
Un interbloqueo (deadlock), también denominado Verklemmung, es un estado en un sistema con varios procesos en el que un conjunto de procesos (como mínimo dos) está bloqueado y cada proceso espera un suceso que solo puede desencadenar otro proceso de ese conjunto. Este estado conduce a una bloqueo del sistema, ya que ninguno de los procesos implicados puede avanzar.

Un ejemplo clásico de interbloqueo es el ya mencionado «problema de los filósofos».

Otro ejemplo es el «interbloqueo por recursos» en los sistemas operativos:

```
Prozess P1:              Prozess P2:
Drucker.P                Scanner.P
Scanner.P                Drucker.P
Aufgabe bearbeiten       Aufgabe bearbeiten
Drucker.V                Scanner.V
Scanner.V                Drucker.V
```

Cuando P1 ha ocupado la impresora y P2 el escáner, ambos procesos esperan el recurso correspondiente del otro y no pueden continuar.

### Condiciones necesarias para los interbloqueos

Para que se produzca un interbloqueo deben cumplirse cuatro condiciones al mismo tiempo (Coffman/Elphick/Shoshani 1971):

1. **Exclusión mutua (mutual exclusion):** Al menos un recurso debe ser utilizado de forma exclusiva por cada proceso implicado.
2. **Retención y espera (hold and wait):** Los procesos ya retienen recursos mientras esperan otros adicionales.
3. **Sin desalojo (no preemption):** Los recursos no pueden ser arrebatados forzadamente a un proceso.
4. **Espera circular (circular wait):** Existe una cadena circular de procesos, en la que cada uno espera un recurso retenido por el siguiente proceso de la cadena.

Estas condiciones, también conocidas como condiciones de Coffman, son necesarias pero no suficientes para que se produzca un interbloqueo. Esto significa que un interbloqueo solo puede producirse si se cumplen las cuatro condiciones, pero no necesariamente tiene que ocurrir, incluso si todas las condiciones se cumplen.

:::image{src="../media/deadlock-bedingungen.svg" alt="Las cuatro condiciones de Coffman: exclusión mutua, retención y espera, sin desalojo, espera circular" caption="Las cuatro condiciones de Coffman — un interbloqueo requiere todas a la vez"}:::

:::quiz{src="03-17-deadlocks.quiz.json"}:::