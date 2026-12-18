---
title: Soporte de hardware: instrucción Test-and-Set
chapter: 03-synchronisation
lesson: 03-06-hardwareunterstuetzung-test-and-set-befehl
order: 6
machine_translated: true
---
### Soporte de hardware: instrucción Test-and-Set

Para mejorar la eficiencia de la espera activa y permitir operaciones atómicas, los procesadores modernos ofrecen instrucciones específicas de hardware como la instrucción «Test-and-Set». Esta instrucción permite comprobar y ajustar una variable en un único paso no interrumpible.

La instrucción «Test-and-Set» se puede representar en pseudocódigo como sigue (es decir, el hardware lo implementa más o menos así):

```
boolean TestAndSet(int* i) {
    if (*i == 0) {
        *i = 1;
        return true;
    } else {
        return false;
    }
}
```

Con ayuda de esta instrucción se puede implementar un mecanismo de bloqueo sencillo:

```
while (TestAndSet(&lock) == FALSE) {}; 
// Kritischer Abschnitt
lock = 0; // Freigabe
```

Esta implementación garantiza que solo un proceso pueda entrar en la sección crítica a la vez.

:::quiz{src="03-06-hardwareunterstuetzung-test-and-set-befehl.quiz.json"}:::