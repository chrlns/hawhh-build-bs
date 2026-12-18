---
title: Conceptos del sistema operativo
chapter: 01-einfuehrung
lesson: 01-07-konzepte
order: 7
machine_translated: true
---
Los sistemas operativos modernos se basan en una serie de conceptos fundamentales que se han desarrollado a lo largo del tiempo. Forman la base de los complejos sistemas software que utilizamos hoy. En este apartado examinaremos más de cerca los componentes más importantes de un sistema operativo y sus funciones.

### Componentes del sistema operativo

Un sistema operativo moderno consta de varios componentes que colaboran para gestionar el hardware y proporcionar una interfaz para los programas de aplicación. Los componentes principales incluyen el núcleo, la shell, los controladores y varios planificadores o administradores.

El **núcleo** constituye la pieza central del sistema operativo y opera en el modo kernel privilegiado con acceso directo al hardware. Es responsable de tareas fundamentales como la gestión de procesos, la gestión de memoria y la coordinación de operaciones de entrada/salida. El núcleo garantiza que las distintas partes del sistema funcionen sin problemas y que los recursos se utilicen de forma eficiente.

:::info{title="Modo kernel y modo usuario"}
El cambio entre el modo kernel y el modo usuario es tarea del núcleo. En el modo kernel, el código en ejecución tiene en principio acceso total al hardware y puede influir en todos los aspectos de la ejecución de programas y de la gestión de memoria. Es fácil comprender que este modo no está pensado para la ejecución de programas de aplicación. Para eso está el modo usuario.

En las CPU x86 (y también en otras arquitecturas) están disponibles distintos niveles de protección, desde el anillo 0 (el de mayor privilegio) hasta el anillo 3 (el de menor privilegio). Teóricamente, el sistema operativo podría usar estos cuatro niveles para definir clases de protección distintas para los procesos. En la práctica, todos los sistemas operativos modernos utilizan solo el anillo 0 (para el núcleo) y el anillo 3 (para los programas de aplicación). El cambio entre estos niveles supone en funcionamiento algo de coste de cálculo.
:::

La **shell** sirve como interfaz de usuario y puede ser gráfica (GUI) o basada en líneas (intérprete de comandos, consola; véase la figura fish-shell). Recibe los comandos del usuario, los interpreta y lanza o detiene procesos en consecuencia. La shell desempeña un papel decisivo en la interacción entre usuario y sistema y a menudo ofrece herramientas para la gestión del sistema y la automatización de tareas.

:::image{src="images/fish-shell" alt="Una shell basada en texto" caption="Una shell basada en texto"}:::

Los **controladores** son componentes de software específicos que hacen posible la comunicación entre el sistema operativo y un hardware concreto. Abstrae la complejidad de las interfaces de hardware y pone a disposición del sistema operativo una interfaz unificada. Si el fabricante del hardware proporciona el controlador, el sistema operativo no tiene que ocuparse de los detalles individuales del hardware específico, sino que puede utilizar una interfaz común, p. ej. USB o PCI.

Los **planificadores** y los distintos **administradores** son responsables de la asignación y la gestión eficientes de los recursos del sistema, como tiempo de CPU, memoria de trabajo y dispositivos de entrada/salida. Desempeñan un papel decisivo para garantizar el rendimiento y la estabilidad del sistema.

:::quiz{src="01-07-konzepte.quiz.json"}:::