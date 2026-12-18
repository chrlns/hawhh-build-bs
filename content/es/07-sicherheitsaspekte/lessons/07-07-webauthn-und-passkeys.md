---
title: WebAuthn y Passkeys
chapter: 07-sicherheitsaspekte
lesson: 07-07-webauthn-und-passkeys
order: 7
machine_translated: true
---
### WebAuthn y Passkeys

WebAuthn (Web Authentication) es un estándar moderno de autenticación en la web, desarrollado por la FIDO Alliance y el World Wide Web Consortium (W3C). Permite inicios de sesión seguros y sin contraseña mediante una autenticación multifactor fuerte.

El concepto de Passkeys se basa en WebAuthn y constituye una implementación cómoda de usar. Los Passkeys funcionan según el principio de la criptografía de clave pública:

1. En el registro, el autenticador (p. ej. un smartphone o una llave de seguridad específica) genera un par de claves.
2. La clave pública se envía al servicio y se vincula con la cuenta de usuario.
3. La clave privada permanece almacenada de forma segura en el dispositivo del usuario.
4. En el inicio de sesión, el servicio solicita una firma, que se crea con la clave privada y se verifica con la clave pública.

Las ventajas de WebAuthn y los Passkeys son variadas:

- Mayor seguridad: protección frente al phishing, el robo de contraseñas y la reutilización de contraseñas
- Mejor usabilidad: inicios de sesión más sencillos y rápidos sin la necesidad de memorizar contraseñas complejas
- Protección de datos: minimización del riesgo de filtraciones de datos, ya que no se almacenan credenciales sensibles en los servidores

La implementación de WebAuthn y los Passkeys representa una autenticación comparativamente más segura y más cómoda de usar. Combina las ventajas de la autenticación por posesión (el dispositivo del usuario) con métodos biométricos o PIN para el desbloqueo local, lo que permite una autenticación multifactor robusta.

En resumen, puede decirse que los sistemas operativos y las aplicaciones modernos apuestan cada vez más por una combinación de diversos mecanismos de autenticación para alcanzar un equilibrio óptimo entre seguridad y usabilidad. La elección del método adecuado depende de las exigencias específicas del sistema, de la necesidad de seguridad y del contexto de uso.

:::quiz{src="07-07-webauthn-und-passkeys.quiz.json"}:::