---
title: Dispositivos de salida
chapter: 06-eingabeausgabe
lesson: 06-06-ausgabegeraete
order: 6
machine_translated: true
---
### Dispositivos de salida

Los dispositivos de salida son la interfaz principal entre el ordenador y el usuario. Aquí consideramos tanto los métodos de salida basados en texto como los gráficos.

#### Salida en modo de texto

El modo de texto es una forma básica de salida que todavía hoy se utiliza en muchos sistemas, en particular durante el arranque o en entornos de consola. En los PCs x86 se utiliza típicamente el VGA Mode 3, que ofrece una resolución de 80x25 caracteres.

La memoria de pantalla en modo de texto suele ser un búfer lineal que, en los sistemas x86, comienza a partir de la dirección 0xB8000. Cada carácter se representa mediante dos bytes: un byte para el código ASCII y otro byte para atributos como el color de primer y segundo plano.

#### Interfaces gráficas de usuario

Los sistemas operativos modernos emplean predominantemente interfaces gráficas de usuario (GUI). Estas se basan en el concepto de framebuffer, un área de memoria lineal en la que cada píxel se representa mediante sus valores de color. El framebuffer se mapea mediante MMIO en el espacio de direcciones virtuales y puede escribirse con operaciones de copia normales.

Un esquema de color típico es RGB, en el que cada píxel se representa mediante tres bytes (para rojo, verde y azul). El framebuffer se copia periódicamente en la memoria gráfica de la tarjeta gráfica para actualizar la pantalla.

Los sistemas GUI más complejos, como el sistema X Window, ofrecen niveles de abstracción adicionales que permiten que varias aplicaciones dibujen en la pantalla al mismo tiempo sin afectarse entre sí.

#### Tarjetas gráficas y su arquitectura

Las tarjetas gráficas modernas son sistemas de gran complejidad que van mucho más allá de la simple representación de píxeles. Son responsables de:

- Renderizado de gráficos 2D y 3D
- Ejecución de cálculos SIMD, en particular para shaders en aplicaciones 3D o para el entrenamiento y la inferencia de modelos de IA
- Codificación y decodificación de vídeo aceleradas por hardware

La programación de tarjetas gráficas se realiza mediante APIs especializadas como OpenGL, Vulkan o DirectX. Estas interfaces abstraen la compleja arquitectura del hardware y permiten a los desarrolladores aprovechar eficientemente la potencia de las GPUs modernas. Vulkan, por su parte, no es más que una capa de abstracción muy fina y permite (y exige) un acceso muy granular al hardware.

La integración de las tarjetas gráficas en el sistema operativo va mucho más allá del concepto tradicional de Block Devices o Character Devices. Los aceleradores gráficos modernos disponen, además de la memoria de vídeo, de procesadores auxiliares propios en los que se ejecutan sistemas operativos especialmente adaptados.

:::quiz{src="06-06-ausgabegeraete.quiz.json"}:::