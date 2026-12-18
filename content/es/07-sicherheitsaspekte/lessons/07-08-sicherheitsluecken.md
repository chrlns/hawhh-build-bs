---
title: Explotación de vulnerabilidades de seguridad
chapter: 07-sicherheitsaspekte
lesson: 07-08-sicherheitsluecken
order: 8
machine_translated: true
---
La explotación de vulnerabilidades de seguridad en sistemas operativos y aplicaciones constituye una amenaza seria para la integridad y la seguridad de los sistemas informáticos. En esta sección se discuten diversas técnicas para explotar debilidades, así como las contramedidas implementadas en los sistemas operativos modernos.

### Ataques de desbordamiento de búfer

Los ataques de desbordamiento de búfer pertenecen a las técnicas clásicas para explotar vulnerabilidades de seguridad en sistemas de software. En este tipo de ataque se escriben en un búfer más datos de los que este puede almacenar, con lo que se sobrescriben áreas de memoria adyacentes. Esto puede llevar a que el atacante manipule el flujo de control del programa y ejecute su propio código.

Un ejemplo típico de desbordamiento de búfer es el uso de funciones no seguras como `strcpy` en C, que no realizan ninguna comprobación del tamaño del búfer. Mediante la sobrescritura dirigida del puntero de retorno en la pila, un atacante puede desviar la ejecución del programa hacia una dirección arbitraria, típicamente hacia código malicioso introducido.

### Protección de ejecución de datos y Return-to-libc

Como reacción a los ataques de desbordamiento de búfer se introdujo la protección de ejecución de datos (Data Execution Prevention, DEP). Las CPU modernas lo admiten mediante el bit NX (No-eXecute), que impide que los datos en segmentos que no son de código puedan ser ejecutados. Esto dificulta para los atacantes ejecutar directamente código introducido.

Como respuesta a esta medida de protección, los atacantes desarrollaron la técnica «Return-to-libc». En lugar de introducir código propio, se manipula el retorno de modo que apunte a una función de biblioteca ya presente en la memoria. Un objetivo habitual es la función `system()` de la biblioteca estándar de C, que permite ejecutar comandos de shell arbitrarios.

### Ataques de reutilización de código

Los ataques de reutilización de código, como Return-Oriented Programming (ROP), representan una evolución del enfoque Return-to-libc. Con esta técnica el atacante busca en el código del programa existente secuencias cortas de código (los llamados *gadgets*) que terminan con una instrucción de retorno. Mediante una concatenación hábil de estos gadgets se puede generar un comportamiento complejo sin introducir código propio.

Este tipo de ataque resulta especialmente eficaz contra sistemas con la protección de ejecución de datos activada, ya que solo se utiliza código ejecutable ya presente.

### Address Space Layout Randomization (ASLR)

Para dificultar los ataques de reutilización de código se introdujo la Address Space Layout Randomization (ASLR). ASLR aleatoriza las direcciones de memoria de los segmentos del programa y de las bibliotecas en cada arranque del programa. Esto dificulta para los atacantes predecir las direcciones exactas de funciones o gadgets.

Aunque ASLR mejora considerablemente la seguridad, no es insalvable. Los atacantes han desarrollado técnicas para eludir ASLR, por ejemplo mediante la explotación de fugas de memoria o mediante ataques repetidos que se apoyan en probabilidades estadísticas.

### Ataques sin cambio de flujo de control

No todos los ataques buscan alterar el flujo de control de un programa. Algunos ataques manipulan en cambio valores de datos para influir en el comportamiento del programa o para extraer información sensible. Este tipo de ataques, a menudo denominados «Data-Only Attacks», son especialmente difíciles de detectar y de prevenir, ya que no causan anomalías evidentes en el transcurso del programa.

:::quiz{src="07-08-sicherheitsluecken.quiz.json"}:::