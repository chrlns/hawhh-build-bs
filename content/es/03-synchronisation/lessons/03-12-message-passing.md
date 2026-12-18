---
title: Paso de mensajes
chapter: 03-synchronisation
lesson: 03-12-message-passing
order: 12
machine_translated: true
---
El paso de mensajes (message passing) es un paradigma de comunicación en el que los procesos o hilos comparten datos intercambiando mensajes. A diferencia de los enfoques de memoria compartida (lo veremos más adelante), el paso de mensajes permite una separación clara de los espacios de direcciones y resulta especialmente adecuado para sistemas distribuidos.

Las operaciones básicas del paso de mensajes son:

- `send(destination, &message)`: Envía un mensaje a un receptor concreto
- `receive(source, &message)`: Recibe un mensaje de un emisor concreto

El paso de mensajes es ventajoso porque la comunicación se reduce al envío y la recepción claros de mensajes y escala bien incluso con muchos participantes en la comunicación.

### Comportamiento de sincronización

El comportamiento de sincronización en el paso de mensajes se puede clasificar en cuatro categorías:

1. Envío bloqueante: El emisor queda bloqueado hasta que el receptor ha confirmado el mensaje.
2. Envío no bloqueante: El emisor continúa su ejecución en cuanto se ha enviado el mensaje.
3. Recepción bloqueante: El receptor queda bloqueado hasta que llega un mensaje.
4. Recepción no bloqueante: El receptor comprueba si hay mensajes entrantes y continúa su ejecución, independientemente de si hay un mensaje disponible.

La elección del comportamiento de sincronización depende de los requisitos específicos de la aplicación y afecta al rendimiento y al comportamiento del sistema.

### Direccionamiento

En el direccionamiento del paso de mensajes se distingue entre direccionamiento directo e indirecto:

- Direccionamiento directo: El emisor especifica explícitamente el receptor del mensaje. Esto requiere que el emisor conozca la identidad del receptor.
- Direccionamiento indirecto: Los mensajes se envían a una estación intermedia (p. ej., un buzón o un puerto), desde la cual el receptor puede recogerlos. Esto permite el desacoplamiento entre emisor y receptor.

El direccionamiento indirecto puede adoptar diversas formas:

- Relación n:m: Buzón general con acceso arbitrario
- Relación n:1: Puerto (solo un receptor puede acceder)
- Relación 1:m: Comunicación por difusión (broadcast)
- Relación 1:1: Pipe (mensaje como flujo de bytes)

El paso de mensajes se puede implementar de diversas formas; en Java, por ejemplo, podría realizarse mediante pipes, que examinaremos en detalle en la siguiente sección.

:::quiz{src="03-12-message-passing.quiz.json"}:::