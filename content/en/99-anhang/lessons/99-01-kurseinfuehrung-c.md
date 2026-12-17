---
title: Short Introduction to C
chapter: 99-anhang
lesson: 99-01-kurseinfuehrung-c
order: 1
machine_translated: true
---
## Overview

Despite efforts to make the programming language Rust suitable for system programming, the older language C is still the most important programming language for system programming. C has comparatively few keywords and a small language scope, but perhaps precisely because of that is very powerful and versatile. It does, however, lack the syntactic elegance of more modern languages.

A C program consists of at least one .c file plus any header files that are included via include directives. The standard library provides function declarations and constants in the corresponding header files.

With

```c
#include <stdio.h>
```

for example, the header file for functions of the standard input/output can be included. The include directives are located at the beginning of the .c file.

Following this are, if applicable, declarations and definitions of global or external variables; however, at minimum the definition of a main function follows, which serves as the entry point into the program.

A HelloWorld program:

```c
#include <stdio.h>

int main() {
    printf("Hello World\n");
    return 0;
}
```

## Data Types

C knows data types for integers and floating-point numbers as well as for characters, and with an extension (C99) or, since C23, also for boolean values.

### Integers

Basically, C knows the integer type (short `int`) for whole numbers.
How long an `int` is depends on the compiler used or on the processor architecture. `int` comprises at least 16 bits, usually 32 bits, and sometimes even 64 bits. The actual length is recorded in the constant `INT_MAX` (defined in `limits.h`).

### Floating-Point Numbers

C knows floating-point numbers with single (`float` with 32 bits) and double precision (`double` with 64 bits) according to the IEEE-754 standard.

In code, the literals for both types can be used:

```c
float f = 3.14f;   // Einfache Genauigkeit
double d = 3.1415; // Doppelte Genauigkeit
```

### Characters and Strings

The character type used is `char`, which is usually 8 bits in size, sometimes 16 bits as well. Character literals are enclosed in single quotation marks.

Example:

```c
	char c = 'A';
```

Unfortunately, C does not know its own string data type for character types; therefore, an array of char must be used, for which at least a string can be used as a literal.

Example:

```c
const char* str = "Hallo Welt";
```

### Boolean Values

For a long time, C had no boolean type; one got by with assigning a numeric value 0 (false) or 1 (true) to a variable. One could even use this in conditionals:

Example:

```c
	int wahr = 1;
	if (wahr) { 
	//..
	}
```

However, this is error-prone, so with the C99 standard a header file
`stdbool.h` was provided, which introduces a data type `bool` with the two possible values `true` or `false`.

Since the C23 standard, this header file is no longer necessary, since the type `bool` is now built in.

### Arrays

*[in progress]*

### User-Defined Types

*[in progress]*

## Statements

*[in progress]*

### Conditionals

*[in progress]*

### Loops

*[in progress]*

## Functions

*[in progress]*