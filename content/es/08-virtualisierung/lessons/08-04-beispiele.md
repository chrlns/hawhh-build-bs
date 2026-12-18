---
title: Ejemplos de soluciones de virtualización
chapter: 08-virtualisierung
lesson: 08-04-beispiele
order: 4
machine_translated: true
---
### Oracle VirtualBox

Oracle VirtualBox es un hipervisor de tipo 2 que originalmente solo ofrecía virtualización x86 con soporte del anfitrión, pero que desde la versión 7.1 también está disponible para anfitriones MacOS/ARM. VirtualBox ofrece múltiples configuraciones de red virtual (NAT, Bridged, Host-only, Internal) y aceleración 3D mediante Guest Additions para invitados populares.

### QEMU

QEMU es un emulador y virtualizador libre con Binary Translation dinámica. Admite una gran variedad de arquitecturas, entre ellas ARM (32 bits y 64 bits), Raspberry Pi, MIPS, x86/x86_64 y SPARC. QEMU puede ejecutar sistemas operativos para diferentes arquitecturas y admite depuración en modo kernel con EXDI.

### Linux Containers (LXC)

Los Linux Containers[^fn1] (LXC) son una forma ligera de proporcionar en un sistema Linux varios entornos de sistema que están aislados entre sí y pueden compartir el núcleo Linux del sistema anfitrión. LXC consta de una serie de herramientas y bibliotecas y utiliza kernel namespaces, AppArmor/SELinux, chroots así como cgroups para proporcionar entornos de sistema separados.

Los contenedores utilizan el núcleo del sistema anfitrión y por tanto también pueden acceder al hardware del anfitrión, pero no necesitan utilizar la misma distribución de Linux. Es concebible hacer que en un anfitrión Debian se ejecuten varios LXC de RedHat-Linux, siempre que todos sean compatibles con la versión del núcleo del anfitrión.

LXC forma parte de todas las distribuciones Linux habituales y normalmente viene con una serie de plantillas con las que se pueden crear LXC con diferentes distribuciones de Linux.

:::try{title="Crear y arrancar un LXC"}
Si las herramientas de LXC están instaladas, se pueden crear y utilizar LXC con facilidad.

Creación de un contenedor con el poco útil nombre `test`, donde la distribución se puede elegir de una lista (también se puede omitir `-P`):
`# lxc-create -n test -t download -P /pfad/zum/containerlager`

Arranque del contenedor:
`# lxc-start -n test -P /pfad/zum/containerlager`

Parada del contenedor:
`# lxc-stop -n test -P /pfad/zum/containerlager`

Normalmente no se asigna ninguna contraseña de root para el contenedor. Desde el sistema anfitrión podemos conectar una shell root del contenedor:
`host# lxc-attach -n test`
`test#`

Si queremos saber qué LXC hay disponibles en el anfitrión y qué estado tienen, podemos usar `lxc-ls -f`.
:::

### FreeBSD Jails

Las FreeBSD Jails son una extensión de chroot, una llamada al sistema para cambiar el directorio raíz de un proceso y de todos sus procesos hijo. Esto permite hacer creer a un proceso que tiene un sistema propio. Los Unix BSD impiden que un proceso pueda salir del entorno chroot, lo que crea una prisión para los procesos.

[^fn1]: [https://linuxcontainers.org](https://linuxcontainers.org)

:::quiz{src="08-04-beispiele.quiz.json"}:::