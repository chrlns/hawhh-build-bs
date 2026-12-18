---
title: Processos e gestão de processos
chapter: 01-einfuehrung
lesson: 01-08-prozesse-und-prozessmanagement
order: 8
machine_translated: true
---
### Processos e gestão de processos

Processos são unidades de execução em um sistema operacional. Um *processo* é essencialmente um programa carregável, carregado na memória. Cada processo tem seu próprio espaço de endereçamento e pode iniciar outros processos, o que leva a uma estrutura em árvore de processos.

A *gestão de processos* é uma das principais tarefas do sistema operacional. Ela abrange a criação, o planejamento e o encerramento de processos, bem como a atribuição de recursos. Os processos podem comunicar-se com o kernel por meio de chamadas de sistema e interagir entre si por meio de vários mecanismos de comunicação entre processos (IPC).

Um aspecto importante da gestão de processos é o *escalonamento (scheduling)*, no qual se decide qual processo recebe tempo de CPU quando. Os sistemas operacionais modernos usam algoritmos de escalonamento complexos para garantir um uso justo e eficiente dos recursos de CPU.

### Sistemas de arquivos

Os sistemas de arquivos são um conceito central nos sistemas operacionais. Eles organizam e gerenciam dados em mídias de armazenamento na forma de arquivos e diretórios. Em sistemas semelhantes a Unix, usa-se o conceito «tudo é um arquivo», ou seja, componentes de hardware também são representados como arquivo (arquivo de dispositivo) e podem, em muitos casos, também ser lidos e gravados como tal.

Os sistemas de arquivos usam uma estrutura hierárquica, na qual os arquivos são organizados em diretórios. Cada processo tem um diretório de trabalho dentro da árvore de diretórios de um sistema de arquivos. O diretório de trabalho pode ser alterado por meio de chamadas de sistema. Os sistemas de arquivos oferecem abstrações como arquivos e diretórios, independentemente do hardware subjacente, e implementam controle de acesso e mecanismos de segurança.

Os sistemas operacionais modernos frequentemente suportam vários tipos de sistemas de arquivos, sendo que muitos sistemas operacionais possuem seu sistema de arquivos padrão. O Windows usa, por exemplo, NTFS, o Linux muitas vezes ext4 e o FreeBSD aposta no moderno sistema de arquivos ZFS. Muitos sistemas de arquivos são construídos internamente de forma semelhante e usam conceitos homogêneos, como, por exemplo, journaling, no qual as operações de escrita são primeiro gravadas em uma espécie de registro (protocolo), para que em quedas de energia a integridade do sistema de arquivos possa ser restaurada mais rapidamente.

### Chamadas de sistema

As chamadas de sistema (syscalls) são a interface entre os programas de aplicação e o sistema operacional. Elas permitem o acesso controlado aos recursos do sistema e formam uma fronteira crítica de segurança entre o modo usuário e o modo kernel.

Chamadas de sistema típicas incluem operações como ler e escrever arquivos, criar e encerrar processos, bem como gerenciar memória. O POSIX define uma interface padronizada para chamadas de sistema em sistemas semelhantes a Unix, enquanto o Windows fornece a API Win32 como interface para funções de sistema.

:::info{title="Chamadas de sistema"}
A implementação das chamadas de sistema varia conforme a arquitetura. Por exemplo, em CPUs x86/amd64 as chamadas de sistema são frequentemente acionadas por instruções especiais como `int 0x80` ou `syscall`. Esses mecanismos permitem a transição segura do modo usuário para o modo kernel, onde a função de sistema propriamente dita é executada.
:::

:::quiz{src="01-08-prozesse-und-prozessmanagement.quiz.json"}:::