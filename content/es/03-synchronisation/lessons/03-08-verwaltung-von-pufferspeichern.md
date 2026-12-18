---
title: Gestión de búferes
chapter: 03-synchronisation
lesson: 03-08-verwaltung-von-pufferspeichern
order: 8
machine_translated: true
---
### Gestión de búferes

Los semáforos son excelentes para la gestión de búferes, en particular en el problema del productor-consumidor. Aquí se utilizan típicamente tres semáforos:

- Un mutex S para sincronizar el acceso al búfer
- Un semáforo general B para contar las plazas del búfer ocupadas
- Un semáforo general F para contar las plazas del búfer libres

Esta combinación permite una gestión eficiente y segura del búfer, coordinando a los productores y los consumidores y evitando errores de desbordamiento o de subdesbordamiento.

**Problema del productor-consumidor**

El problema del productor-consumidor es un ejemplo clásico de la aplicación de semáforos. Describe una situación en la que uno o varios procesos productores depositan datos en un búfer común, mientras que uno o varios procesos consumidores extraen esos datos del búfer. El reto consiste en sincronizar el acceso al búfer y asegurar que no se produzcan ni desbordamiento (es decir, demasiados elementos para el búfer) ni subdesbordamiento.

La solución con semáforos se ve típicamente así:

```
// Initialisierung
mutex = 1; // Mutex für den Pufferzugriff
full = 0;  // Zähler für belegte Plätze
empty = n; // Zähler für freie Plätze, n = Puffergröße

// Erzeuger-Prozess
while (true) {
    item = produce_item();
    P(empty);
    P(mutex);
    insert_item(item);
    V(mutex);
    V(full);
}

// Verbraucher-Prozess
while (true) {
    P(full);
    P(mutex);
    item = remove_item();
    V(mutex);
    V(empty);
    consume_item(item);
}
```

Esta implementación garantiza que los productores y los consumidores accedan de forma coordinada al búfer, sin que surjan conflictos ni pérdidas de datos.

:::quiz{src="03-08-verwaltung-von-pufferspeichern.quiz.json"}:::