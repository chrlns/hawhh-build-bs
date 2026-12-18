---
title: Soluciones de software para la espera activa
chapter: 03-synchronisation
lesson: 03-05-softwareloesungen-fuer-aktives-warten
order: 5
machine_translated: true
---
### Soluciones de software para la espera activa

Existen distintas soluciones de software para implementar la espera activa que intentan cumplir los requisitos básicos de la exclusión mutua. Una solución conocida es el algoritmo de Peterson, presentado en 1981 por Gary L. Peterson. Este algoritmo garantiza la exclusión mutua para dos procesos sin necesidad de soporte de hardware.

El algoritmo de Peterson utiliza dos variables compartidas:

- `turn`: Una variable que indica qué proceso puede entrar en la sección crítica a continuación.
- `interested`: Un array de booleanos que indica si un proceso está interesado en entrar en la sección crítica. Con dos procesos P0 y P1, `interested[0]` representa a P0 e `interested[1]` representa a P1. La variable también se denomina a veces `flag`.

Este es el pseudocódigo del algoritmo de Peterson para dos procesos:

```
// Variablen für einen kritischen Abschnitt
int turn;  // Initialisiert mit 0 oder 1
boolean interested[2];  // Beide auf false initialisiert

// Prozedur für Prozess Pi (i = 0 oder 1)
void enter_critical_section(int i) {
	int other = 1 - i;     // Index des anderen Prozesses
	interested[i] = true;  // Zeige Interesse am Betreten des kritischen Abschnitts
	turn = other;  // Setze turn auf den anderen Prozess
	while (turn != i && interested[other]) {  // Aktives Warten
		// Warte, bis entweder turn auf i gesetzt wird oder 
		// der andere Prozess nicht mehr interessiert ist
	}
}

void leave_critical_section(int i) {
	interested[i] = false;  // Zeige kein Interesse mehr
}
```

En resumen (`interested` también se denomina a veces `flag`): el proceso Pi primero declara su interés (`interested[i] = true`) y después cede la prioridad al otro proceso (`turn = 1 - i`). Mientras `turn != i` **y** el otro proceso esté interesado, Pi permanece en el bucle (espera activa). En cuanto una de las condiciones deja de cumplirse, Pi entra en la sección crítica; al salir, vuelve a poner `interested[i]` a `false`.

Un ejemplo con P0 y P1:

1. P0 llama a `enter_critical_section(0)`: `interested[0] = true`, `turn = 1`.
2. P1 llama a `enter_critical_section(1)`: `interested[1] = true`, `turn = 0`.
3. P0 comprueba: `turn` vale ahora 0 (P1 ha puesto turn en P0), por lo que la condición del bucle `turn != 0` no se cumple — P0 sale del bucle y entra en la sección crítica. P1 comprueba: `turn != 1` e `interested[0]` son ambos verdaderos, P1 espera activamente.
4. P0 sale de la sección: `interested[0] = false`. Con esto también se resuelve la condición de espera de P1 — P1 entra en la sección crítica.

Debido a la comprobación activa y frecuente de las condiciones, el algoritmo no es eficiente en el uso de recursos; sin embargo, en sistemas sin soporte de hardware para la sincronización puede resultar perfectamente útil.

:::quiz{src="03-05-softwareloesungen-fuer-aktives-warten.quiz.json"}:::