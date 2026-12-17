---
title: Examples of Virtualization Solutions
chapter: 08-virtualisierung
lesson: 08-04-beispiele
order: 4
machine_translated: true
---
### Oracle VirtualBox

Oracle VirtualBox is a type-2 hypervisor that originally only offered x86 virtualization with host support, but has been available for MacOS/ARM hosts since version 7.1. VirtualBox offers multiple virtual network configurations (NAT, bridged, host-only, internal) and 3D acceleration via guest additions for popular guests.

### QEMU

QEMU is a free emulator and virtualizer with dynamic binary translation. It supports a wide variety of architectures, including ARM (32-bit and 64-bit), Raspberry Pi, MIPS, x86/x86_64, and SPARC. QEMU can run operating systems for different architectures and supports kernel-mode debugging with EXDI.

### Linux Containers (LXC)

Linux Containers[^fn1] (LXC) are a lightweight way to provide several system environments on a Linux system that are isolated from each other and can share the Linux kernel of the host system. LXC consists of a number of tools and libraries and uses kernel namespaces, AppArmor/SELinux, chroots, and cgroups to provide separated system environments.

Although the containers use the kernel of the host system and can therefore also access the hardware of the host, they do not have to use the same Linux distribution. It is conceivable to run several RedHat Linux LXCs on a Debian host, provided they all cooperate with the kernel version of the host.
LXC is part of all common Linux distributions and usually comes with a number of templates with which LXC can be created using different Linux distributions.

:::try{title="Creating and starting LXC"}
If the LXC tools are installed, LXC can easily be created and used.

Creating a container with the not-very-useful name `test`, where the distribution can be selected from a list (`-P` can also be omitted):
`# lxc-create -n test -t download -P /pfad/zum/containerlager`

Starting the container:
`# lxc-start -n test -P /pfad/zum/containerlager`

Stopping the container:
`# lxc-stop -n test -P /pfad/zum/containerlager`

Usually, no root password is assigned for the container. We can attach ourselves from the host system to a root shell of the container:
`host# lxc-attach -n test`
`test#`

If we want to know which LXCs are available on the host and what status they have, we can use `lxc-ls -f`.
:::

### FreeBSD Jails

FreeBSD Jails are an extension of chroot, a system call for changing the root directory of a process and all child processes. This makes it possible to make a process believe that it has a system of its own. BSD Unices prevent a process from leaving the chroot environment, which creates a prison for processes.

[^fn1]: [https://linuxcontainers.org](https://linuxcontainers.org)

:::quiz{src="08-04-beispiele.quiz.json"}:::