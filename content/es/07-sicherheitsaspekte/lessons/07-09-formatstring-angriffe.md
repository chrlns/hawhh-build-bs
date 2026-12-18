---
title: Ataques de cadena de formato
chapter: 07-sicherheitsaspekte
lesson: 07-09-formatstring-angriffe
order: 9
machine_translated: true
---
### Ataques de cadena de formato

Los ataques de cadena de formato explotan debilidades en la implementación de funciones como `printf`. Si a una función así se le pasa directamente una cadena de formato controlada por el usuario, un atacante puede usar especificadores de formato especiales como `%n` para sobrescribir posiciones de memoria arbitrarias.

Este tipo de ataque es especialmente insidioso, ya que se las arregla sin desbordamiento de búfer y a menudo resulta más difícil de detectar. Un manejo cuidadoso de las cadenas de formato y el uso de alternativas seguras como `snprintf` son contramedidas importantes.

### Punteros colgantes (Dangling Pointers)

Los punteros colgantes se originan cuando un puntero apunta a un área de memoria que ya se ha liberado. Si esta área de memoria se reasigna más tarde y se rellena con datos, el puntero colgante puede utilizarse para acceder a esos nuevos datos o manipularlos.

Este tipo de debilidad puede conducir a errores sutiles y difíciles de encontrar, que los atacantes pueden explotar. Un manejo cuidadoso de la memoria y el uso de técnicas como «fijar a cero» los punteros después de la liberación pueden ayudar a evitar tales problemas.

### Ataques por inyección de comandos

Los ataques de inyección de comandos se producen cuando las entradas no confiables se incrustan directamente en comandos del sistema. Un ejemplo clásico es el uso de la función `system()` en C con entradas definidas por el usuario.

Por ejemplo, un programa que copia archivos podría estar implementado como sigue:

```c
system("cp file1 file2");
```

Si un atacante obtiene el control de la entrada, podría insertar comandos maliciosos:

```c
system("cp file1 file2; rm -rf /");
```

Esto no solo ejecutaría la función de copia prevista, sino que también intentaría borrar todo el sistema de archivos.

Para impedir tales ataques, los desarrolladores nunca deberían incrustar entradas de usuario sin comprobar directamente en comandos del sistema. En su lugar, deberían utilizarse APIs seguras que permitan una separación clara entre comandos y datos.

En resumen, puede decirse que la explotación de vulnerabilidades de seguridad es un campo complejo y en constante evolución. Los sistemas operativos modernos implementan una gran variedad de mecanismos de protección para dificultar estos ataques. Aun así, la vigilancia de los desarrolladores y de los administradores de sistemas sigue siendo decisiva para proteger los sistemas frente a nuevas técnicas de ataque en evolución.

:::quiz{src="07-09-formatstring-angriffe.quiz.json"}:::