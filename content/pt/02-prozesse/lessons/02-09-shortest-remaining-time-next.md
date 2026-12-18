---
title: Shortest Remaining Time Next
chapter: 02-prozesse
lesson: 02-09-shortest-remaining-time-next
order: 9
machine_translated: true
---
#### Shortest Remaining Time Next

Esta é uma variante preemptiva do algoritmo SJF. Aqui, o processo com o tempo de execução remanescente mais curto é selecionado. Quando um novo processo chega, seu tempo de execução é comparado com o tempo restante do processo atualmente em execução. Se o tempo do novo processo for mais curto, o processo em execução é interrompido. Este algoritmo otimiza o tempo de resposta para processos curtos, mas também pode levar à inanição (starvation) de processos mais longos.

#### Round-Robin

Round-Robin é um algoritmo amplamente difundido para sistemas interativos. A cada processo é atribuída uma fatia de tempo fixa (quantum). Quando ela se esgota, o processo é interrompido e movido para o final da fila de prontos (Ready-Queue). Essa abordagem garante justiça (fairness) e impede a monopolização da CPU por processos individuais. A escolha ótima do tamanho do quantum é importante: fatias de tempo muito curtas levam a um overhead excessivo por trocas de contexto frequentes, enquanto fatias de tempo muito longas pioram o tempo de resposta (interatividade) para processos curtos.

Round-Robin é frequentemente empregado na uma ou outra variante, muitas vezes em combinação com classes de prioridade.

:::info{title="Interrupção de processos em execução"}
Como o sistema operacional interrompe um processo em execução?
Isso é possível com uma interrupção de timer (Timer-Interrupt): o kernel programa o timer para a duração do quantum e o manipulador de interrupção (interrupt handler) do timer faz com que o escalonador (scheduler) seja chamado. O escalonador pode então selecionar o próximo processo.

Deve ser assegurado, é claro, que o processo em execução não possa desativar nem alterar as interrupções. No modo de usuário (User Mode) isso não é possível para ele.
:::

#### Escalonamento baseado em prioridade

Nessa abordagem, a cada processo é atribuída uma prioridade. O escalonador (scheduler) seleciona sempre o processo com a prioridade mais alta. As prioridades podem ser estáticas (atribuídas fixamente) ou dinâmicas (ajustadas durante o tempo de execução) ou uma combinação de ambos (prioridade base fixa com componente dinâmica). Muitas vezes, o método Round-Robin é aplicado dentro de uma classe de prioridade. Uma extensão desse conceito é o Multilevel Feedback Queueing, no qual os processos podem trocar entre diferentes classes de prioridade com base em seu comportamento.

### Escalonamento tradicional do UNIX

O escalonamento tradicional do UNIX baseia-se em um algoritmo de multilevel feedback com Round-Robin dentro das classes de prioridade individuais. As prioridades são recalculadas regularmente (tipicamente uma vez por segundo), levando em consideração o consumo de CPU, um valor «nice» e uma prioridade base. Esse sistema favorece processos interativos e permite aos usuários influenciar a prioridade de seus processos ajustando o valor nice.

### Escalonamento no Windows

O Windows NT também utiliza um sistema de multilevel feedback com 32 classes de prioridade, divididas em duas categorias: «Tempo real» (16-31) e «Variável» (0-15). O sistema escalona (schedult) threads em vez de processos. Na categoria variável, as prioridades são ajustadas dinamicamente, sendo que a prioridade de uma thread aumenta quando ela aguarda por um evento e diminui quando ela consome uma fatia de tempo inteira. O Windows oferece também APIs que permitem aos desenvolvedores controlar as prioridades de processos e threads.

:::quiz{src="02-09-shortest-remaining-time-next.quiz.json"}:::