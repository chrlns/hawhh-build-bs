---
title: Ejecuciones sensibles al tiempo (race conditions)
chapter: 03-synchronisation
lesson: 03-03-zeitkritische-ablaeufe-race-conditions
order: 3
machine_translated: true
---
### Ejecuciones sensibles al tiempo (race conditions)

Una *race condition* se produce cuando el resultado de una operación depende de la secuencia temporal o del sincronismo de otros eventos incontrolables. En entornos multiproceso o multihilo, las race conditions pueden llevar a un comportamiento impredecible y a inconsistencias en los datos.

Un ejemplo típico de race condition es el incremento simultáneo de una variable compartida por varios hilos. Si la operación no es atómica, pueden producirse resultados erróneos.

Un ejemplo:
Supongamos que tenemos una cuenta bancaria con un saldo de 100 euros. Dos personas (procesos), Alice y Bob, que ambos tienen acceso a la cuenta, intentan retirar 50 euros al mismo tiempo.

El retiro se realiza en dos pasos:

1. Verificación del saldo: Si el saldo es suficiente, se aprueba el retiro.
2. Actualización del saldo: El saldo se reduce en el importe retirado.

Ahora ocurre lo siguiente:

- Alice verifica el saldo y ve que hay 100 euros. Aprueba el retiro de 50 euros.
- Antes de que Alice pueda actualizar el saldo, Bob verifica el saldo y también ve 100 euros. Él también aprueba el retiro de 50 euros.
- Alice actualiza el saldo a 50 euros ($100 - 50 = 50$).
- Bob actualiza el saldo a 50 euros ($100 - 50 = 50$), sin saber que Alice ya ha retirado 50 euros.

El resultado es que ahora el saldo asciende a 50 euros, aunque se han retirado en total 100 euros. Este es un ejemplo clásico de race condition, en la que dos procesos (Alice y Bob) acceden simultáneamente a un recurso común (la cuenta bancaria) y los resultados son inconsistentes.

Para evitar las race conditions, hay que emplear mecanismos de sincronización como bloqueos mutex, semáforos u operaciones atómicas, que examinaremos más en detalle más adelante. Estos garantizan que las secciones críticas del código se ejecuten en un orden controlado y predecible.

La detección y la corrección de race conditions es uno de los mayores desafíos en el desarrollo de sistemas concurrentes. Las herramientas de desarrollo modernas y los análisis estáticos de código pueden ayudar a identificar potenciales race conditions de forma temprana.

:::quiz{src="03-03-zeitkritische-ablaeufe-race-conditions.quiz.json"}:::