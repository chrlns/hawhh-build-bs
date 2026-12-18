---
title: Fundamentos del hardware de E/S
chapter: 06-eingabeausgabe
lesson: 06-01-io-hardware
order: 1
machine_translated: true
---
## Descripción general

Las operaciones de entrada/salida constituyen la interfaz entre el mundo abstracto de las aplicaciones de software y la realidad física de los componentes de hardware. Este capítulo se dedica a la compleja interacción entre el sistema operativo, el software de aplicación y los diversos dispositivos de entrada/salida de un sistema informático.

Comenzamos con una consideración del hardware de E/S fundamental. Aquí distinguimos entre dispositivos orientados a bloques y orientados a caracteres, y examinamos el papel de los controladores como intermediarios entre el sistema operativo y los dispositivos periféricos. Se prestará atención especial a las diversas técnicas de acceso, incluyendo el acceso basado en puertos, el Memory-Mapped I/O y el Direct Memory Access (DMA).

A continuación nos dedicamos a los aspectos relacionados con el software de la gestión de entrada/salida. Analizamos los objetivos y la arquitectura por capas del software de E/S y consideramos diversas estrategias de implementación, como la entrada/salida programada y la entrada/salida guiada por interrupciones. El papel central de los controladores de dispositivos y el concepto de E/S de UNIX también se examinan detalladamente.

Después echaremos un vistazo a algunos componentes de hardware de especial importancia para la entrada/salida. Entre ellos se incluyen los medios de almacenamiento fijo, tanto en forma de discos duros mecánicos como de unidades de estado sólido (SSD) modernas, así como relojes y temporizadores, que son imprescindibles para el control basado en el tiempo del sistema operativo. En el ámbito de los dispositivos de salida consideramos tanto la salida tradicional en modo de texto como las interfaces gráficas de usuario modernas y la compleja arquitectura de las tarjetas gráficas modernas.

Finalmente, nos dedicaremos a los retos de la planificación de E/S y a las estrategias de optimización que emplean los sistemas operativos modernos para garantizar un uso eficiente y justo de los recursos de entrada/salida.

La entrada/salida (E/S, por sus siglas en inglés I/O) es un componente elemental de cualquier sistema informático y permite la interacción entre el ordenador y su entorno. El sistema operativo desempeña aquí un papel central como gestor del hardware, ya que lo inicializa, controla los accesos y garantiza una distribución segura y justa de los recursos.

### Dispositivos de entrada/salida

Los dispositivos de entrada/salida se pueden clasificar, desde el punto de vista de la programación, en diferentes clases. Entre los dispositivos de entrada se cuentan, por ejemplo, periféricos como teclados, ratones y sensores, mientras que las pantallas, las impresoras y los brazos robóticos representan dispositivos de salida típicos (bueno, quizá los brazos robóticos todavía no sean tan típicos). Los dispositivos de almacenamiento, como los discos duros o los DVD, pueden utilizarse tanto para entrada como para salida. Una clasificación gruesa distingue entre dispositivos orientados a bloques (Block Devices) y dispositivos orientados a caracteres (Character Devices), aunque también existen dispositivos que no se pueden asignar de forma inequívoca.

:::quiz{src="06-01-io-hardware.quiz.json"}:::