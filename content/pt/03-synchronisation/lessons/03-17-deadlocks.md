---
title: Deadlocks
chapter: 03-synchronisation
lesson: 03-17-deadlocks
order: 17
machine_translated: true
---
Um deadlock, também chamado de impasse ( Verklemmung), é um estado em um sistema com vários processos no qual um conjunto de processos (pelo menos dois) está bloqueado e cada processo espera por um evento que só pode ser provocado por outro processo desse conjunto. Esse estado leva a um bloqueio do sistema, pois nenhum dos processos envolvidos pode progredir.

Um exemplo clássico de deadlock é o já mencionado «problema do jantar dos filósofos».

Outro exemplo é o «deadlock de recursos» em sistemas operacionais:

```
Prozess P1:              Prozess P2:
Drucker.P                Scanner.P
Scanner.P                Drucker.P
Aufgabe bearbeiten       Aufgabe bearbeiten
Drucker.V                Scanner.V
Scanner.V                Drucker.V
```

Quando P1 ocupou a impressora e P2 o scanner, ambos os processos esperam pelo respectivo outro recurso e não podem continuar.

### Condições necessárias para deadlocks

Para que um deadlock ocorra, quatro condições precisam estar satisfeitas simultaneamente (Coffman/Elphick/Shoshani 1971):

1. **Exclusão mútua (mutual exclusion):** pelo menos um recurso deve ser usado de forma exclusiva por cada processo envolvido.
2. **Manter e esperar (hold and wait):** os processos já retêm recursos enquanto aguardam por outros.
3. **Sem preempção (no preemption):** os recursos não podem ser tomados à força de um processo.
4. **Espera circular (circular wait):** existe uma cadeia circular de processos, na qual cada um espera por um recurso que é retido pelo próximo processo da cadeia.

Essas condições, também conhecidas como condições de Coffman, são necessárias, mas não suficientes para a ocorrência de um deadlock. Isso significa que um deadlock só pode ocorrer se as quatro condições estiverem satisfeitas, mas não necessariamente ocorrerá mesmo quando todas as condições estiverem satisfeitas.

:::image{src="../media/deadlock-bedingungen.svg" alt="As quatro condições de Coffman: exclusão mútua, manter e esperar, sem preempção, espera circular" caption="As quatro condições de Coffman — um deadlock exige todas ao mesmo tempo"}:::

:::quiz{src="03-17-deadlocks.quiz.json"}:::