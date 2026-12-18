---
title: Amenazas y fundamentos de la seguridad del sistema operativo
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
machine_translated: true
---
## Visión general

En el mundo interconectado y digitalizado, los aspectos de seguridad de los sistemas operativos desempeñan un papel central. Constituyen la base para la protección de los datos, la integridad de los sistemas y la disponibilidad de los servicios. Este capítulo se dedica a la temática de la seguridad del sistema operativo.

Comenzamos con una visión general del panorama de amenazas y de la motivación de los distintos tipos de atacantes. Esta reflexión nos lleva a la pregunta fundamental de si es posible construir sistemas completamente seguros. En este contexto se introduce el concepto de Trusted Computing Base.

Un aspecto central del capítulo son los mecanismos de control de acceso y de gestión de recursos. Examinamos los conceptos de dominios de protección, listas de control de acceso y Capabilities, que permiten a los sistemas operativos controlar y supervisar de forma precisa el acceso a los recursos críticos.

La autenticación de usuarios constituye otra componente de la seguridad del sistema. Analizamos diversos métodos de autenticación, desde los clásicos procedimientos basados en contraseñas hasta técnicas como las contraseñas de un solo uso y los procedimientos challenge-response, pasando por enfoques biométricos y estándares modernos como WebAuthn.

Finalmente, nos dedicamos al estudio de vulnerabilidades de seguridad y técnicas de ataque específicas. Consideramos los ataques de desbordamiento de búfer, los ataques de reutilización de código y métodos más sutiles como los ataques de cadena de formato. Además, discutimos contramedidas como la protección de ejecución de datos y Address Space Layout Randomization, que los sistemas operativos modernos implementan para dificultar tales ataques.

La seguridad de los sistemas operativos reviste gran importancia para la integridad y la fiabilidad de los sistemas informáticos modernos. Los sistemas operativos constituyen la base de todas las aplicaciones y servicios que se construyen sobre ellos, por lo que su seguridad desempeña un papel central en la seguridad global de un sistema. La motivación para ocuparse intensivamente de la seguridad del sistema operativo surge de las diversas amenazas a las que están expuestos los sistemas informáticos.

Estas amenazas se pueden clasificar en tres categorías principales, que corresponden directamente con los objetivos fundamentales de protección de la seguridad informática: confidencialidad, integridad y disponibilidad. El peligro de la revelación de datos confidenciales amenaza la confidencialidad, mientras que la posibilidad de manipulación de datos pone en peligro la integridad. Los ataques que buscan la denegación de servicio (Denial of Service) amenazan la disponibilidad de los sistemas y los servicios.

Para hacer frente eficazmente a estas amenazas, es esencial implementar mecanismos de protección robustos en los sistemas operativos. Estos mecanismos deben ser capaces de controlar con precisión el acceso a los recursos y de garantizar una autenticación fiable de los usuarios. Además, es de gran importancia evitar errores típicos del software, que pueden dar lugar a vulnerabilidades y debilidades en el software cercano al sistema.

:::quiz{src="07-01-bedrohungen-grundlagen.quiz.json"}:::