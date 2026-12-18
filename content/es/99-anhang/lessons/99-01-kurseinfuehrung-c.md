---
title: Breve introducción a C
chapter: 99-anhang
lesson: 99-01-kurseinfuehrung-c
order: 1
machine_translated: true
---
## Resumen

A pesar de los esfuerzos por hacer del lenguaje de programación Rust un lenguaje apto para la programación de sistemas, el lenguaje más antiguo, C, sigue siendo el lenguaje de programación más importante para la programación de sistemas. C tiene comparativamente pocas palabras clave y un reducido alcance del lenguaje, pero es precisamente por eso, quizá, muy potente y versatile. Le falta, eso sí, la elegancia sintáctica de lenguajes más modernos.

Un programa en C consta de al menos un archivo .c más eventuales archivos de cabecera, que se incorporan mediante una instrucción de inclusión. La biblioteca estándar proporciona declaraciones de funciones y constantes en los archivos de cabecera correspondientes.

Con

```c
#include <stdio.h>
```

puede incorporarse, por ejemplo, el archivo de cabecera para las funciones de la entrada/salida estándar. Las instrucciones de inclusión se sitúan al principio del archivo .c.

A continuación siguen, en su caso, declaraciones y definiciones de variables globales o externas; no obstante, como mínimo sigue la definición de una función main, que sirve como punto de entrada al programa.

Un programa HelloWorld:

```c
#include <stdio.h>

int main() {
    printf("Hello World\n");
    return 0;
}
```

## Tipos de datos

C conoce tipos de datos para números enteros y de coma flotante, así como para caracteres y, con una extensión (C99) o ya desde C23, también para valores booleanos.

### Números enteros

En principio, C conoce el tipo entero (`int` en corto) para números enteros.

Cuánto mide un `int` depende del compilador utilizado o de la arquitectura del procesador. Como mínimo, `int` abarca 16 bits, normalmente 32 bits o a veces incluso 64 bits. La longitud real queda reflejada en la constante `INT_MAX` (definida en `limits.h`).

### Números de coma flotante

C conoce números de coma flotante con precisión simple (`float` con 32 bits) y precisión doble (`double` con 64 bits) según el estándar IEEE-754.

En el código se pueden utilizar los literales para ambos tipos:

```c
float f = 3.14f;   // Einfache Genauigkeit
double d = 3.1415; // Doppelte Genauigkeit
```

### Caracteres y cadenas de caracteres

Como tipo de carácter se utiliza `char`, que normalmente ocupa 8 bits, a veces también 16 bits. Los literales char se escriben entre comillas simples.

Ejemplo:

```c
	char c = 'A';
```

Lamentablemente, C no conoce un tipo de dato string propio para tipos de carácter; por ello, hay que utilizar una matriz de char, para la que al menos se puede utilizar una cadena de caracteres como literal.

Ejemplo:

```c
const char* str = "Hallo Welt";
```

### Valores booleanos

Durante mucho tiempo C no tuvo un tipo booleano; se solventaba asignando a un valor numérico 0 (false) o 1 (true). Esto se podía usar incluso en ramificaciones:

Ejemplo:

```c
	int wahr = 1;
	if (wahr) { 
	//..
	}
```

Esto, sin embargo, es propenso a errores, de modo que con el estándar C99 se proporcionó un archivo de cabecera
`stdbool.h` que introduce un tipo de dato `bool` con los dos posibles valores `true` o `false`.

Desde el estándar C23 este archivo de cabecera ya no es necesario, ya que el tipo `bool` está ahora integrado de forma fija en el lenguaje.

### Matrices

*[en progreso]*

### Tipos definidos por el usuario

*[en progreso]*

## Instrucciones

*[en progreso]*

### Ramificación

*[en progreso]*

### Bucle

*[en progreso]*

## Funciones

*[en progreso]*