---
title: Estados y gestión de procesos
chapter: 02-prozesse
lesson: 02-03-prozessverwaltung
order: 3
machine_translated: true
---
### Pseudo-paralelismo

En los sistemas operativos modernos se crea la ilusión de paralelismo mediante un concepto llamado pseudo-paralelismo o multiprogramación. Este concepto permite ejecutar varios procesos aparentemente al mismo tiempo, incluso cuando solo se dispone de un único procesador. Aunque hoy en día suele haber siempre varios núcleos de CPU disponibles, típicamente el número de procesos es muy superior al número de núcleos de CPU. Por tanto, hay varios procesos a la vez en la memoria de trabajo y compiten por los recursos disponibles, en particular el tiempo de CPU. El sistema operativo realiza un cambio regular del proceso activo, y en cada cambio se guardan los contenidos de los registros, es decir, el contexto del proceso. Este procedimiento se denomina cambio de contexto. La asignación de la CPU a un proceso la realiza un componente especial del sistema operativo, el llamado planificador (scheduler). El pseudo-paralelismo se logra mediante el rápido cambio entre los procesos, que para el usuario normalmente no es perceptible ($< 50$ ms). Esto mejora el rendimiento percibido del sistema a costa de la eficiencia global, ya que el planificador consume tiempo de CPU.

### Estados de los procesos

Durante su vida, un proceso atraviesa distintos estados.

Los estados fundamentales que un proceso puede adoptar son:

- Listo (Ready): el proceso está preparado para ejecutarse y espera a que el planificador se lo asigne a la CPU.
- En ejecución (Running): el proceso está siendo ejecutado actualmente por la CPU.
- Bloqueado (Waiting): el proceso espera a un suceso, por ejemplo, la finalización de una operación de E/S.

Además de estos estados principales, existen también los estados «Creado» (en la creación del proceso) y «Terminado» (al terminar el proceso). El paso entre estos estados lo controla el sistema operativo y se basa en decisiones de planificación y sucesos del sistema. Un proceso en el estado «Listo» puede ser seleccionado por el planificador y pasar al estado «En ejecución». Un proceso en ejecución puede volver al estado «Listo» bien por la expiración de su porción de tiempo (preemption) o bien pasar al estado «Bloqueado» debido a una operación que bloquee. En cuanto se produce el suceso esperado, un proceso bloqueado vuelve al estado «Listo».

:::image{src="../media/prozess-zustandsdiagramm.svg" alt="Diagrama de estados: Nuevo, Listo, En ejecución, Bloqueado, Finalizado, con sus transiciones" caption="El modelo de estados de un proceso en resumen"}:::

### Creación de procesos

En los sistemas operativos la creación de nuevos procesos ocurre constantemente y por diversas razones. Entre los motivos principales se cuenta la inicialización del sistema al arrancar (boot), en la que se lanzan procesos iniciales como procesos de primer plano para la interacción con el usuario y procesos de fondo (demonios o servicios). Otras ocasiones son las llamadas al sistema por parte de procesos en ejecución, las solicitudes de los usuarios al iniciar programas y el inicio de trabajos por lotes en sistemas de procesamiento por lotes. La implementación de la creación de procesos se realiza normalmente mediante una llamada al sistema.

:::quiz{src="02-03-prozessverwaltung.quiz.json"}:::
