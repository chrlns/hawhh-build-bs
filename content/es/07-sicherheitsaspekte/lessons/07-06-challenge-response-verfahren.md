---
title: Procedimientos challenge-response
chapter: 07-sicherheitsaspekte
lesson: 07-06-challenge-response-verfahren
order: 6
machine_translated: true
---
### Procedimientos challenge-response

En los procedimientos challenge-response, el servidor envía un desafío (Challenge) al cliente, que debe responder a él con una respuesta correspondiente (Response).

Un ejemplo sencillo de un procedimiento así podría ser el siguiente:

1. El cliente elige un algoritmo secreto, p. ej. $f(x) = x^2$.
2. En el inicio de sesión el servidor elige un número aleatorio, p. ej. $x = 7$, y calcula $f(7) = 7^2 = 49$.
3. El servidor envía el Challenge $y_1 = 7$ al cliente.
4. El cliente, que conoce el algoritmo, calcula igualmente $f(7) = 7^2 = 49$.
5. El cliente envía la Response $y_2 = 49$ al servidor.
6. El servidor compara la Response $y_2$ con el valor esperado precalculado en el paso 2, $f(7) = 49$, y en caso de coincidencia concede el acceso.

En la práctica se utilizan por supuesto funciones más complejas, a menudo funciones hash criptográficas, que pueden variar según la hora del día u otros factores. Este procedimiento ofrece la ventaja de que el secreto propiamente dicho (el algoritmo) nunca se transmite por la red.

### Autenticación por posesión

En la autenticación por posesión se concede el acceso cuando el usuario tiene en su posesión física un dispositivo o un token determinado. Un ejemplo típico de ello son las smartcards.

Las smartcards contienen un microchip integrado que puede realizar operaciones criptográficas. En la autenticación, el sistema se comunica con la smartcard, de forma similar al procedimiento challenge-response. La ventaja radica en que la clave privada nunca sale de la smartcard, lo que aumenta la seguridad.

Las implementaciones de este concepto incluyen también llaves de seguridad de hardware o el uso de smartphones como dispositivos de autenticación.

### Autenticación biométrica

La autenticación biométrica utiliza características físicas o conductas únicas para identificar a los usuarios. Entre las características biométricas habituales se encuentran:

- Huellas dactilares
- Reconocimiento facial
- Patrones de iris
- Perfiles de voz
- Geometría de la mano
- Análisis de la marcha

Los procedimientos biométricos ofrecen la ventaja de que no se pueden olvidar ni perder como las contraseñas o los tokens. Sin embargo, también conllevan sus propios desafíos, como la necesidad de hardware específico para captar las características y las consideraciones éticas en cuanto al almacenamiento y procesamiento de datos biométricos.

Otro aspecto importante es la inmutabilidad de las características biométricas: mientras que una contraseña comprometida se puede cambiar sin más, con una huella dactilar esto no es posible. Por ello, los sistemas biométricos deben protegerse especialmente cuidadosamente contra falsificaciones y ataques de repetición (replay).

:::quiz{src="07-06-challenge-response-verfahren.quiz.json"}:::