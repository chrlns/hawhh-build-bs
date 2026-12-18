---
title: Tipos de atacantes y sus motivaciones
chapter: 07-sicherheitsaspekte
lesson: 07-02-angreifertypen-und-ihre-motive
order: 2
machine_translated: true
---
### Tipos de atacantes y sus motivaciones

La diversidad de los posibles atacantes y de sus motivaciones plantea un desafío particular para la seguridad del sistema operativo. Entre los posibles atacantes se cuentan:

- Actores criminales
- Organizaciones gubernamentales (p. ej. el ejército o los servicios de inteligencia)
- Empresas
- Hackers (en el sentido de la ética hacker)

Los intereses financieros suelen impulsar a los actores criminales y, en algunos casos, también a las empresas. Los intereses estratégicos suelen estar en primer plano en las actividades de organizaciones gubernamentales y de empresas competidoras. Los hackers en el sentido tradicional de la ética hacker pueden estar motivados por desafíos intelectuales o por el deseo de descubrir debilidades.

### Desafíos en la construcción de sistemas seguros

El desarrollo de sistemas informáticos verdaderamente seguros plantea un desafío enorme. En teoría es posible verificar sistemas de software respecto de su corrección, pero en la práctica resulta extremadamente laborioso y a menudo no realizable.

La complejidad de los sistemas informáticos modernos conduce a un comportamiento no determinista, lo que dificulta predecir y controlar todos los posibles estados del sistema. Además, la retrocompatibilidad a menudo exige mantener componentes más antiguos, posiblemente menos seguros. El enorme esfuerzo que sería necesaria una verificación completa supera en la mayoría de los casos los recursos disponibles.

Como enfoque de solución para estos desafíos se ha consolidado el concepto de Trusted Computing Base (TCB). Este concepto tiene por objeto minimizar la parte crítica para la seguridad de un sistema y implementarla y verificarla con especial cuidado.

### Concepto de Trusted Computing Base

La Trusted Computing Base abarca todos los componentes de un sistema informático que son esenciales para su seguridad. Incluye elementos de hardware y de software que juntos constituyen la base para hacer cumplir la política de seguridad del sistema.

El objetivo al implementar una TCB es mantener el alcance de los componentes críticos para la seguridad lo más reducido posible. Esto facilita una revisión y un aseguramiento exhaustivos de dichos componentes. La TCB incluye típicamente el núcleo del sistema operativo, partes relevantes para la seguridad del hardware (como, por ejemplo, mecanismos de gestión de memoria) y servicios básicos de seguridad.

Un aspecto esencial de la TCB es que todas las decisiones de seguridad deben ser tomadas o aplicadas por sus componentes. Cada parte del sistema que se encuentra fuera de la TCB se considera potencialmente no segura y no debe tener influencia alguna sobre las decisiones críticas para la seguridad.

La implementación de una TCB efectiva requiere una planificación y un diseño cuidadosos. Deben definirse interfaces claras entre la TCB y el resto del sistema, y la integridad de la TCB debe garantizarse en todo momento. En los sistemas modernos se suelen emplear mecanismos de seguridad basados en hardware, como Trusted Platform Modules (TPM), para proteger y verificar la integridad de la TCB.

:::quiz{src="07-02-angreifertypen-und-ihre-motive.quiz.json"}:::