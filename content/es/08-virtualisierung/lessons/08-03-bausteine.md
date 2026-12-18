---
title: Componentes técnicos de la virtualización
chapter: 08-virtualisierung
lesson: 08-03-bausteine
order: 3
machine_translated: true
---
### CPU virtual

Una CPU virtual (VCPU) representa un estado de CPU para una VM. El VMM cambia, en el cambio de contexto, del proceso de VM a un estado de VCPU. Una VCPU por VM significa que en el anfitrión se ejecuta un proceso de VM por cada VM.

### Trap-and-Emulate

Trap-and-Emulate es un mecanismo que permite que una VM ejecute código en modo kernel para su sistema operativo invitado. El proceso de VM se ejecuta típicamente en modo usuario del anfitrión. Cuando la VM ejecuta código privilegiado que requiere el modo kernel físico, esto provoca en el anfitrión un error que se intercepta mediante un trap en el VMM. El VMM emula entonces la instrucción privilegiada y actualiza la VCPU.

### Binary Translation

Binary Translation es un método en el que el VMM sustituye las instrucciones privilegiadas del sistema invitado por instrucciones no privilegiadas que modifican el estado de la VCPU como se desea. Para ello, el VMM debe interponerse en la ejecución de la VCPU. El caché (caching) puede mejorar aquí el rendimiento.

### Nested Page Tables (NPTs)

Las Nested Page Tables, también conocidas como Second Level Address Translation (SLAT), son un método en el que la CPU admite una capa adicional de paginación, transparente para los sistemas operativos invitados. Sin soporte de la CPU se denominan Shadow Page Tables. Con soporte de la CPU se denominan Extended Page Tables (EPT).

:::quiz{src="08-03-bausteine.quiz.json"}:::