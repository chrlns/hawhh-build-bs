---
title: Capabilities
chapter: 07-sicherheitsaspekte
lesson: 07-04-capabilities
order: 4
machine_translated: true
---
### Capabilities

Las Capabilities representan un enfoque alternativo de control de acceso, que se distingue de las ACL. Con este concepto los derechos de acceso no se almacenan por objeto, sino por sujeto (proceso o usuario). Cada proceso dispone de una lista de Capabilities que definen sus operaciones permitidas sobre objetos determinados.

Una ventaja esencial de las Capabilities radica en su eficiencia durante la ejecución. Como un proceso lleva consigo sus derechos de acceso directamente, no es necesario recorrer listas de control de acceso, lo que consume tiempo. Esto puede conducir a mejoras de rendimiento considerables, en particular en sistemas con verificaciones de acceso frecuentes.

Además, las Capabilities apoyan muy bien el principio de encapsulación de los procesos. Un proceso solo puede acceder a los objetos para los que posee explícitamente Capabilities. Esto facilita la implementación del principio del mínimo privilegio y puede aumentar la seguridad del sistema global.

Sin embargo, el enfoque de Capabilities también conlleva desafíos. Un inconveniente esencial es la dificultad de retirar o modificar los derechos de acceso sobre un objeto determinado. Como los derechos se almacenan de forma descentralizada en los procesos, un cambio de este tipo requiere potencialmente recorrer y actualizar todos los procesos del sistema.

Pese a estos desafíos, las Capabilities se aplican en diversos sistemas operativos modernos y arquitecturas de seguridad, a menudo en combinación con otros mecanismos de control de acceso. Ofrecen, en particular en sistemas distribuidos y arquitecturas de microkernel, posibilidades interesantes para implementar un control de acceso de grano fino.

La elección entre ACL y Capabilities —o una combinación de ambos enfoques— depende de las exigencias y características específicas de cada sistema. Los sistemas operativos modernos tienden a implementar marcos flexibles que admiten diversos mecanismos de control de acceso y que permiten así un ajuste óptimo a distintas exigencias de seguridad.

:::quiz{src="07-04-capabilities.quiz.json"}:::