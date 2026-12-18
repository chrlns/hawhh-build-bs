---
title: Tipos de virtualização
chapter: 08-virtualisierung
lesson: 08-02-typen
order: 2
machine_translated: true
---
### Hypervisor tipo 0

Um hypervisor tipo 0 é uma implementação baseada em hardware, incorporada diretamente no firmware e não realizada como software. Esse tipo de hypervisor permite a divisão de um sistema em vários sistemas virtuais com CPUs dedicadas, memória de trabalho separada e dispositivos de I/O próprios.

### Hypervisor tipo 1

Um hypervisor tipo 1 é executado diretamente no hardware no modo kernel e implementa drivers de dispositivo próprios. Ele oferece escalonamento (scheduling) de CPU, gerenciamento de memória e gerenciamento de entrada/saída (I/O) e permite a execução de vários sistemas operacionais convidados, que não percebem que estão virtualizados.

### Hypervisor tipo 2

Um hypervisor tipo 2 é executado como um processo de aplicação no sistema operacional host. Tanto o sistema operacional host quanto o sistema operacional convidado não sabem que a virtualização está acontecendo. Esse tipo de hypervisor tende a ter um desempenho geral inferior em comparação com hypervisores tipo 0 ou tipo 1 e requer privilégios administrativos para utilizar recursos de assistência de hardware.

:::image{src="../media/vmm-typen.svg" alt="Comparação de pilhas: tipo 1 (bare metal) com hypervisor diretamente no hardware, tipo 2 (hospedado) com hypervisor como aplicação sobre o sistema operacional host" caption="Comparação entre hypervisor tipo 1 (bare metal) e tipo 2 (hospedado)"}:::

### Paravirtualização

A paravirtualização apresenta aos sistemas operacionais convidados um sistema de hardware semelhante, mas não idêntico. Os sistemas operacionais convidados precisam ser especialmente adaptados para funcionar em hardware virtualizado. Esse método utiliza abstrações de dispositivos simples e eficientes e buffers de memória compartilhados entre o convidado e o VMM.

### Virtualização de ambiente de programação

Linguagens de programação como Java são projetadas de modo a executar em um ambiente virtual sob medida. A Java Virtual Machine (JVM) oferece métodos específicos para gerenciamento de segurança e gerenciamento de memória e permite a execução independente de plataforma de programas.

### Emulação

A emulação é um método para executar programas em uma arquitetura de hardware diferente da originalmente prevista. Cada instrução do sistema convidado é traduzida para a linguagem do hardware de destino. Esse método é lento e pode ser cerca de 10 vezes mais lento do que a execução nativa.

### Containers de aplicação

Containers são um método para isolar aplicações dentro de um sistema host. Eles são mais leves do que outros métodos de virtualização e requerem menos recursos do sistema. Containers podem ser iniciados e encerrados rapidamente, de forma semelhante a processos. Exemplos são FreeBSD Jails, Solaris Zones e Linux LXC.

Soluções de containers semelhantes e ainda mais leves, como Docker ou Podman, utilizam métodos de virtualização semelhantes e permitem isolar de forma eficaz, por exemplo, serviços de rede como servidores web do sistema host.

:::quiz{src="08-02-typen.quiz.json"}:::