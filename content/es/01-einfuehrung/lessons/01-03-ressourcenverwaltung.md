---
title: Gestión de recursos
chapter: 01-einfuehrung
lesson: 01-03-ressourcenverwaltung
order: 3
machine_translated: true
---
### Gestión de recursos

Otro aspecto central de un sistema operativo es la gestión eficiente de los recursos de hardware disponibles (recursos del sistema) (Tanenbaum 1995, p. 7). Esto incluye:

- Planificación del tiempo de CPU (planificación)
- Gestión de memoria (memoria de trabajo y memoria fija)
- Gestión de dispositivos de entrada y salida (en general: hardware)
- Coordinación de procesos e hilos en concurrencia

El sistema operativo debe garantizar que los recursos limitados del sistema informático se utilicen de forma eficiente. Decide qué programa puede acceder a qué recursos y cuándo, y se asegura de una distribución justa de los recursos entre los programas en ejecución.

Un ejemplo gráfico de la gestión de recursos es la ejecución de varios programas al mismo tiempo. El sistema operativo debe decidir cómo se reparte el tiempo de CPU entre los programas, cómo se asigna la memoria de trabajo disponible y cómo se resuelven los conflictos en accesos simultáneos a componentes de hardware.

Gracias a esta amplia gestión de recursos, el sistema operativo permite el funcionamiento eficiente y paralelo de varios programas en un único sistema informático, lo que constituye la base de los sistemas multitarea modernos (Silberschatz et al. 2018). El desarrollo posterior de los sistemas operativos se produjo por tanto a partir de la necesidad simple de hacerlo, porque de otro modo el hardware, cada vez más complejo, no podía utilizarse de forma provechosa. Una razón para echar un breve vistazo a la historia de los sistemas operativos.

:::quiz{src="01-03-ressourcenverwaltung.quiz.json"}:::