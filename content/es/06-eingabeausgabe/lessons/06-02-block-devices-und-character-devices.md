---
title: Block Devices y Character Devices
chapter: 06-eingabeausgabe
lesson: 06-02-block-devices-und-character-devices
order: 2
machine_translated: true
---
### Block Devices y Character Devices

*Los Block Devices* transmiten datos siempre por bloques, típicamente en tamaños de 512 a 32768 bytes. Una característica esencial es el acceso aleatorio a estos bloques de datos, ya que cada bloque es direccionable de forma directa. Los discos duros y las SSD son ejemplos clásicos de Block Devices.

*Los Character Devices*, por su parte, envían o reciben un flujo continuo de caracteres, que no son direccionables individualmente. Representantes típicos son los ratones, los teclados y los dispositivos de red. El acceso a un Character Device, por ejemplo la lectura desde un socket, se realiza carácter a carácter, aunque en muchos lugares se emplean (o pueden emplearse) búferes que también nos permiten procesar los datos por bloques. Sin embargo, estos bloques no son direccionables y siempre solo recibimos el siguiente bloque.

Es importante tener en cuenta que esta clasificación no siempre es inequívoca. Algunos dispositivos, como las memorias USB, pueden funcionar, según el contexto, tanto como Block Device como como Character Device.

### Controladores y su funcionamiento

Los controladores son componentes esenciales de la arquitectura de E/S, que funcionan como intermediarios entre el procesador principal y los dispositivos de entrada/salida. Pueden estar integrados en la placa base, implementados como tarjeta de expansión separada o directamente en el propio dispositivo. Sus principales tareas incluyen el control y la supervisión de los dispositivos conectados.

Un controlador típico dispone de al menos dos interfaces: una para comunicarse con el procesador o la memoria principal, y otra para controlar el dispositivo específico. Además, los controladores suelen poseer una memoria interna (búfer) y registros especiales para el control y la supervisión del estado.

La comunicación entre el sistema operativo y los controladores se realiza mediante diversos mecanismos, que se explican con más detalle en el siguiente apartado.

:::quiz{src="06-02-block-devices-und-character-devices.quiz.json"}:::