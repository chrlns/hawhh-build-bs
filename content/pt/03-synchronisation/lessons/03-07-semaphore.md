---
title: Semáforos
chapter: 03-synchronisation
lesson: 03-07-semaphore
order: 7
machine_translated: true
---
Os semáforos são um conceito de sincronização de processos introduzido em 1965 por Edsger W. Dijkstra. Um semáforo é um mecanismo de bloqueio que bloqueia ou libera processos sob determinadas condições. A estrutura básica de um semáforo consiste em uma variável de contagem inteira $S \geq 0$, uma fila de espera para processos e duas funções de acesso atômicas:

- P(S) («passar»): tenta obter a permissão para passar. Com S == 0, o processo é enfileirado na fila de espera; caso contrário, S é decrementado e o processo pode entrar.
- V(S) («sair»): sinaliza a saída da seção crítica, incrementa S e acorda, se necessário, um processo em espera.

A implementação de semáforos é feita tipicamente pelo sistema operacional, sendo a não interrupção das operações garantida por suporte de hardware (por exemplo, pela instrução «test-and-set»).

### Semáforos genéricos

Semáforos genéricos são inicializados com um valor n > 0 e podem ser usados para gerenciar vários recursos. As operações P(S) e V(S) são definidas da seguinte forma:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S--;

V(S): S++;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Semáforos genéricos são especialmente adequados para o gerenciamento de buffers e para o cumprimento de condições de ordem, como no problema do «produtor-consumidor».

### Semáforos binários (mutex)

Um semáforo binário, às vezes chamado de mutex (mutual exclusion), é um caso especial do semáforo genérico, em que S só pode assumir os valores 0 e 1. Ele é tipicamente usado para a exclusão mútua no acesso a recursos compartilhados. As operações são semelhantes às dos semáforos genéricos, mas S é ajustado diretamente para 1 na operação V:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S = 0;

V(S): S = 1;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Mutexes são frequentemente implementados em linguagens de programação ou em bibliotecas de threading como pthreads.

Embora um mutex seja considerado um caso especial de semáforo, em bibliotecas como pthreads existe uma diferença decisiva na prática: semáforos podem usualmente ser usados por qualquer processo sem restrições. Qualquer processo pode chamar P ou V. Um mutex usualmente só pode ser desbloqueado pelo processo que também o bloqueou.

:::quiz{src="03-07-semaphore.quiz.json"}:::