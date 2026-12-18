---
title: Exemplos de soluções de virtualização
chapter: 08-virtualisierung
lesson: 08-04-beispiele
order: 4
machine_translated: true
---
### Oracle VirtualBox

Oracle VirtualBox é um hypervisor tipo 2 que originalmente oferecia apenas virtualização x86 com suporte do host, mas desde a versão 7.1 também está disponível para hosts MacOS/ARM. O VirtualBox oferece várias configurações de rede virtuais (NAT, Bridged, Host-only, Internal) e aceleração 3D por meio de Guest Additions para convidados populares.

### QEMU

O QEMU é um emulador e virtualizador livre com binary translation dinâmica. Ele suporta uma variedade de arquiteturas, entre elas ARM (32 bits e 64 bits), Raspberry Pi, MIPS, x86/x86_64 e SPARC. O QEMU pode executar sistemas operacionais para várias arquiteturas e suporta depuração (debugging) em modo kernel com EXDI.

### Linux Containers (LXC)

Os Linux Containers[^fn1] (LXC) são uma maneira leve de fornecer, em um sistema Linux, vários ambientes de sistema que podem compartilhar o kernel Linux do sistema host, isolados entre si. O LXC consiste em um conjunto de ferramentas e bibliotecas e utiliza Kernel Namespaces, AppArmor/SELinux, chroots e cgroups para fornecer ambientes de sistema separados.

Os containers utilizam o kernel do sistema host e, com isso, também podem acessar o hardware do host, mas não precisam usar a mesma distribuição Linux. É concebível executar vários LXCs RedHat Linux em um host Debian, desde que todos funcionem com a versão do kernel do host.

O LXC faz parte de todas as distribuições Linux comuns e vem, em geral, com uma série de templates com os quais é possível criar LXCs com diferentes distribuições Linux.

:::try{title="Criar e iniciar um LXC"}
Se as ferramentas LXC estiverem instaladas, é possível criar e usar LXCs facilmente.

Criação de um container com o pouco útil nome `test`, em que a distribuição pode ser selecionada a partir de uma lista (`-P` também pode ser omitido):
`# lxc-create -n test -t download -P /pfad/zum/containerlager`

Início do container:
`# lxc-start -n test -P /pfad/zum/containerlager`

Parada do container:
`# lxc-stop -n test -P /pfad/zum/containerlager`

Normalmente não é atribuída nenhuma senha de root ao container. Podemos nos conectar, a partir do sistema host, a um shell root do container:
`host# lxc-attach -n test`
`test#`

Se quisermos saber quais LXCs estão disponíveis no host e qual o seu estado, podemos usar `lxc-ls -f`.
:::

### FreeBSD Jails

As FreeBSD Jails são uma extensão do chroot, uma chamada de sistema para alterar o diretório raiz de um processo e de todos os seus processos filhos. Isso permite fingir a um processo que ele possui um sistema próprio. Os sistemas BSD-Unix impedem que um processo deixe o ambiente chroot, o que cria uma prisão para processos.

[^fn1]: [https://linuxcontainers.org](https://linuxcontainers.org)

:::quiz{src="08-04-beispiele.quiz.json"}:::