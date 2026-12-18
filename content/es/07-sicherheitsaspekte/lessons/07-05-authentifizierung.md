---
title: Mecanismos de autenticación
chapter: 07-sicherheitsaspekte
lesson: 07-05-authentifizierung
order: 5
machine_translated: true
---
La autenticación de usuarios garantiza que solo las personas autorizadas obtengan acceso a sistemas y recursos. En esta sección se presentan diversos mecanismos de autenticación que se basan en distintos principios: algo que el usuario sabe, posee o es.

:::image{src="../media/authentifizierung-faktoren.svg" alt="Tres categorías de autenticación: lo que se sabe (contraseña, PIN), lo que se posee (tarjeta con chip, token, smartphone), lo que se es (biometría)" caption="Las tres categorías de autenticación y los procedimientos típicos"}:::

### Protección por contraseña

La protección por contraseña sigue siendo uno de los métodos de autenticación más extendidos. Aquí los usuarios se identifican mediante la introducción de un nombre de usuario y de una contraseña correspondiente. Pese a su sencillez y difusión, este enfoque presenta algunas debilidades inherentes.

Un problema principal de la protección por contraseña reside en la tendencia humana a elegir contraseñas débiles o fáciles de adivinar. Además, los usuarios suelen reutilizar contraseñas en varios sistemas, lo que compromete aún más la seguridad. El olvido de los usuarios constituye otro desafío, que a menudo lleva a prácticas poco seguras como anotar las contraseñas.

Para hacer frente a estos problemas, los sistemas modernos suelen recurrir a políticas de contraseñas, que establecen requisitos mínimos de complejidad y longitud de las contraseñas. Adicionalmente se implementan mecanismos como la autenticación de dos factores para aumentar la seguridad.

### Contraseñas de un solo uso (One-Time-Passwords)

Las contraseñas de un solo uso (OTP) suponen una mejora respecto de las contraseñas estáticas, ya que utilizan para cada autenticación una contraseña nueva y única. Un enfoque clásico para ello es el método de Lamport, que se basa en una cadena de hash unidireccional.

En el método de Lamport en primer lugar se elige una contraseña secreta «s» y se fija un número $n$ de contraseñas de un solo uso deseadas. Las contraseñas de un solo uso se generan después aplicando repetidamente una función hash criptográfica $f$:

- $P_n = f(f(f(f(s))))$
- $P_{n-1} = f(f(f(s)))$
- $P_{n-2} = f(f(s))$
- ...

En cada autenticación se utiliza la siguiente contraseña de la cadena y después se descarta. Este procedimiento ofrece una mayor seguridad que las contraseñas estáticas, ya que incluso si se intercepta una contraseña no es posible deducir contraseñas futuras.

Veamos el procedimiento con un ejemplo sencillo: en lugar de una contraseña textual simplemente usamos números y nuestra función hash es muy sencilla (y definitivamente no criptográficamente segura). Elegimos $f(x) = (3 x^2 + 5) \mod 11$ y queremos generar tres contraseñas ($n=3$). Como contraseña inicial secreta tomamos el número $13$.

Por tanto, calculamos tres contraseñas de un solo uso:

- $P_1 = f(13) = (3\cdot 13^2 + 5) \mod 11 = 6$
- $P_2 = f(f(13)) = f(P_1) = f(6) = 3$
- $P_3 = f(P_2) = 10$

Para autenticarse se utiliza ahora la contraseña con el número más grande. Una vez usada con éxito, se descarta. Interceptada la contraseña, esto no ayuda a un atacante, ya que para ello tendría que romper la función hash (criptográfica). (En nuestro ejemplo esto sería trivial)

:::quiz{src="07-05-authentifizierung.quiz.json"}:::