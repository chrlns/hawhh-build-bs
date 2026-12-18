---
title: Espera activa
chapter: 03-synchronisation
lesson: 03-04-aktives-warten
order: 4
machine_translated: true
---
La espera activa, también denominada «Busy Waiting», es una técnica de sincronización en la que un proceso comprueba continuamente el estado de una condición hasta que esta se cumple. Durante la espera activa, el proceso consume tiempo de CPU sin realizar trabajo productivo. Este método se emplea típicamente en situaciones en las que se espera que el tiempo de espera sea muy corto o cuando no hay otros mecanismos de sincronización disponibles.

El principio básico de la espera activa se puede ilustrar con un bucle sencillo:

```
while (!condition) {
    // Kontinuierliches Überprüfen der Bedingung
}
// Bedingung ist erfüllt, Fortfahren mit der Ausführung
// Verhindern, dass andere Prozesse die while-Schleife verlassen
condition = false;

.. // Anweisungen im kritischen Abschnitt

// Kritischen Abschnitt verlassen
condition = true;
```

Lo problemático del código anterior es que la comprobación de la condición en el bucle while y la entrada en la sección crítica mediante el ajuste de la variable `condition` no son atómicas. No podemos estar seguros de que entre ambas instrucciones no se produzca un cambio de tarea ni de que un segundo proceso no esté ejecutando en ese mismo momento las mismas instrucciones.

Para ello necesitamos o bien el apoyo del hardware (ver la sección Soporte de hardware: instrucción Test-and-Set) o bien debemos encontrar una solución de software más inteligente (ver la sección Soluciones de software para la espera activa).

Aunque la espera activa puede ser útil en determinados escenarios, a menudo es ineficiente, ya que utiliza recursos de CPU de forma activa. En Linux la espera activa se emplea en el núcleo en contadas ocasiones, cuando una técnica de sincronización más avanzada causaría demasiado overhead, p. ej., cuando el núcleo solo tiene que esperar unos pocos ciclos de CPU a que cambie la condición.

:::quiz{src="03-04-aktives-warten.quiz.json"}:::