---
title: Pipes
chapter: 03-synchronisation
lesson: 03-14-pipes
order: 14
machine_translated: true
---
### Pipes

Os pipes são um mecanismo clássico do UNIX para comunicação entre processos, que permite um fluxo de dados unidirecional entre processos. Eles funcionam segundo o princípio FIFO (first in, first out) e oferecem um método simples, mas eficaz, para a troca de dados.

Os pipes têm uma capacidade fixa (buffer interno), de pelo menos 512 bytes (segundo o padrão POSIX), tipicamente um múltiplo do tamanho da página. O Linux usa por padrão 16 páginas como buffer (veja `PIPE_DEF_BUFFERS` em `include/linux/pipe_fs_i.h`), ou seja, dependendo do tamanho da página, por exemplo, 64 KiB. O tamanho pode ser consultado e alterado com a função `fcntl`.

Eles suportam operações bloqueantes de leitura e escrita. O UNIX garante nesse contexto a exclusão mútua no acesso aos pipes.

Existem dois tipos de pipes no UNIX:

1. Pipes sem nome: esses só podem ser usados entre processos relacionados e são criados com a chamada de sistema «pipe».
2. Pipes com nome (FIFOs): esses permitem a comunicação entre processos não relacionados e são visíveis no sistema de arquivos.

O funcionamento dos pipes pode ser descrito da seguinte forma:

- Um processo que escreve é executado imediatamente se ainda houver espaço suficiente no pipe. Caso contrário, ele é bloqueado.
- Um processo que lê é bloqueado se quiser ler mais bytes do que atualmente estão presentes no pipe.

Os pipes são especialmente úteis para a implementação de pipelines em shell scripts e para formas simples de comunicação entre processos em sistemas UNIX.

**Pipes em Java**

Em Java, os pipes são implementados pelas classes `PipedInputStream` e `PipedOutputStream`. Elas oferecem uma forma simples de comunicação unidirecional entre threads dentro do mesmo processo.

Exemplo de uso de pipes em Java:

```java
PipedOutputStream pout = new PipedOutputStream();
PipedInputStream pin = new PipedInputStream(pout);

// Schreiben in die Pipe
pout.write(data);

// Lesen aus der Pipe
int byteData = pin.read();
```

Os pipes em Java são bloqueantes: `write()` bloqueia quando o pipe está cheio, e `read()` bloqueia quando o pipe está vazio. Isso corresponde ao comportamento de um buffer limitado no problema do produtor-consumidor.

O message passing, especialmente na forma de pipes, oferece uma forma flexível e eficiente de comunicação entre processos, que pode ser usada tanto em sistemas locais quanto em sistemas distribuídos.

:::quiz{src="03-14-pipes.quiz.json"}:::