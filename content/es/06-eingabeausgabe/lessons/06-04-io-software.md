---
title: Fundamentos del software de E/S
chapter: 06-eingabeausgabe
lesson: 06-04-io-software
order: 4
machine_translated: true
---
El software de entrada/salida forma una interfaz entre el hardware y los programas de aplicación en un sistema operativo. Abstrae la complejidad del hardware subyacente y ofrece una interfaz unificada para los programas de aplicación, al tiempo que garantiza un uso eficiente de los recursos.

### Objetivos y capas del software de entrada/salida

Los objetivos principales del software de entrada/salida incluyen:

- Proporcionar una interfaz unificada al hardware para simplificar la programación
- Gestión eficiente de los recursos y posibilidad de accesos en paralelo
- Garantizar los aspectos de seguridad
- Optimizar la carga de los dispositivos minimizando al mismo tiempo la carga de recursos centrales como la CPU y la memoria

El software de entrada/salida se divide en varias capas, donde cada capa cumple tareas específicas y se apoya en las capas inferiores. Una arquitectura por capas típica podría ser la siguiente:

De abajo hacia arriba:
1. Nivel de hardware (dispositivos físicos y controladores)
2. Manejador de interrupciones
3. Controladores de dispositivos
4. Software de E/S independiente del dispositivo
5. Procesos de usuario y aplicaciones

:::image{src="../media/io-schichten.svg" alt="Modelo de capas del software de E/S: aplicación, capa independiente del dispositivo, controlador de dispositivos, controlador, dispositivo físico" caption="Las capas del software de entrada/salida de arriba abajo"}:::

### Interrupciones y su tratamiento

Las interrupciones son interrupciones asíncronas del flujo normal de programación de la CPU y desempeñan un papel central en la gestión eficiente de las operaciones de E/S. El flujo de un tratamiento de interrupciones incluye típicamente los siguientes pasos:

1. Un dispositivo señala una interrupción a través del Programmable Interrupt Controller (PIC).
2. La CPU interrumpe su ejecución actual y guarda su estado.
3. Se ejecuta el manejador de interrupciones correspondiente.
4. Tras finalizar el tratamiento, se restaura el estado de la CPU.
5. La ejecución normal continúa.

Las interrupciones permiten al sistema operativo reaccionar rápidamente a los sucesos sin tener que consultar constantemente el estado de los dispositivos (polling).

### Controladores de dispositivos

Los controladores de dispositivos son componentes de software especiales que funcionan como interfaz entre el sistema operativo y dispositivos de hardware específicos. Tienen las siguientes tareas principales:

- Inicialización del dispositivo de E/S al arrancar el sistema
- Preparación y activación de operaciones de E/S
- Reacción a las interrupciones de los dispositivos
- Tratamiento de errores

Los controladores de dispositivos pueden implementarse como procesos propios o como funciones internas del sistema operativo. Su integración en el sistema operativo puede realizarse mediante su integración en el núcleo, su carga al arrancar el sistema o su carga dinámica en tiempo de ejecución.

En Linux, los controladores de dispositivos suelen implementarse como módulos del núcleo. Un módulo de este tipo puede cargarse en el núcleo en ejecución con las instrucciones `insmod` o `modprobe`.

### Concepto de E/S de UNIX

El concepto de E/S de UNIX se caracteriza por su sencillez y coherencia comparativas. Sus rasgos esenciales son:

- Integración de todos los dispositivos en el sistema de archivos como *special files* (en el directorio `/dev/`)
- Uso de funciones estándar como `open()`, `close()`, `read()`, `write()` para el acceso a los dispositivos
- Función `ioctl()` adicional para operaciones específicas del dispositivo
- Acceso mediante i-nodos especiales con Major y Minor Device Numbers para identificar el tipo y la instancia del dispositivo

:::quiz{src="06-04-io-software.quiz.json"}:::