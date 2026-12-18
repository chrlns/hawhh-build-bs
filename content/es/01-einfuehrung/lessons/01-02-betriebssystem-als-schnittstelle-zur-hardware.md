---
title: El sistema operativo como interfaz hacia el hardware
chapter: 01-einfuehrung
lesson: 01-02-betriebssystem-als-schnittstelle-zur-hardware
order: 2
machine_translated: true
---
### El sistema operativo como interfaz hacia el hardware

El sistema operativo funciona como capa intermediaria entre el hardware físico y el software de aplicación. Cumple así las siguientes funciones:

- Abstracción de los complejos detalles del hardware
- Proporcionar una interfaz de programación (API) estandarizada para las aplicaciones
- Gestión del acceso a los recursos de hardware
- Coordinación de solicitudes en concurrencia de distintas aplicaciones
- Simplificación del uso del hardware para los programas de aplicación
- Proporcionar una interfaz unificada para distintos componentes de hardware
- Hacer posible la portabilidad del software entre distintas plataformas de hardware

En la estructura de un sistema informático, el sistema operativo se sitúa entre el hardware (incluido BIOS/firmware) y los programas de aplicación. Constituye así una capa intermedia esencial que oculta ante las aplicaciones y los usuarios la complejidad del hardware subyacente.

:::image{src="../media/rechner-schichten.svg" alt="Modelo de capas: programas de aplicación sobre el sistema operativo sobre el hardware, acceso solo mediante llamadas al sistema" caption="El sistema operativo como capa intermediaria entre el hardware y las aplicaciones"}:::
Los programas de aplicación deben ser capaces de utilizar el hardware del sistema informático; de lo contrario, no podrían ejecutarse en absoluto. Para que estos programas de aplicación no tengan que adaptarse de forma costosa al hardware más diverso, el sistema operativo ofrece interfaces estandarizadas para los programas de aplicación.

Un ejemplo: un editor de texto quiere cargar un archivo y por ello llama a la función de sistema `open` seguida de `read`. El archivo deseado se abre y su contenido se devuelve al editor de texto.

Sin las dos funciones de sistema, un editor de texto tendría que hacer al menos lo siguiente: identificar el medio físico de datos a partir de la ruta del archivo (p. ej., un SSD), luego indicar al controlador del SSD que se lea el primer bloque del sistema de archivos, esperar hasta que el bloque se haya cargado, buscar en el bloque después del bloque del directorio, subdirectorio, etc., averiguar qué bloques de datos pertenecen al archivo, ordenar al controlador del SSD que lea esos bloques, etc.

Paralelamente habría que encargarse de que el puntero del ratón se mueva mientras el impaciente usuario espera la carga del archivo, y mucho más.

Como ven: ¡el sistema operativo quita a las aplicaciones un montón de trabajo molesto! Funciona como una especie de «máquina ampliada» (Tanenbaum 1995, p. 5), que hace que el ordenador aparezca ante las aplicaciones y los usuarios como una unidad abstracta y más manejable. Oculta la complejidad y la particularidad de las interfaces de hardware detrás de interfaces de sistema operativo simplificadas y unificadas. Así, el ordenador se convierte en una «caja negra», cuya complejidad interna permanece en gran medida invisible para el usuario y para los programas de aplicación.

Los programas de aplicación pueden portarse por tanto de manera relativamente sencilla de un sistema operativo a otro, siempre que las interfaces se mantengan (en lo fundamental) iguales. La API POSIX es tal interfaz de sistema operativo estandarizada, que se utiliza sobre todo en sistemas similares a Unix. Define en particular llamadas al sistema y funciones de shell.

:::quiz{src="01-02-betriebssystem-als-schnittstelle-zur-hardware.quiz.json"}:::