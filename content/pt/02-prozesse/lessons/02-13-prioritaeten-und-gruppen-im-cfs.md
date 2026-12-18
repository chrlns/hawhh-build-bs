---
title: Prioridades e grupos no CFS
chapter: 02-prozesse
lesson: 02-13-prioritaeten-und-gruppen-im-cfs
order: 13
machine_translated: true
---
### Prioridades e grupos no CFS

O CFS também leva em consideração prioridades e implementa um conceito de agrupamento para garantir uma distribuição justa de recursos.

As prioridades são concretizadas no CFS por meio de uma ponderação do tempo de execução virtual. A fórmula para a atualização do tempo de execução virtual (`vruntime`) é:

$$ \texttt{vruntime } += t \cdot ( \text{ Gewichtung basierend auf nice-Wert}) $$

Isso significa que um valor nice baixo (prioridade mais alta) leva a um aumento mais lento da vruntime, enquanto um valor nice alto (prioridade mais baixa) leva a um aumento mais rápido. Isso faz com que tasks com prioridade baixa migrem mais rapidamente para a direita na árvore vermelho-preta e, portanto, sejam selecionadas com menos frequência.

O conceito de grupos de tasks permite que o CFS garanta justiça (fairness) não apenas entre tasks individuais, mas também entre grupos de tasks. Cada grupo recebe um valor de vruntime comum, que é usado para as decisões de escalonamento (scheduling) entre os grupos. Dentro de um grupo, o algoritmo do CFS é então novamente aplicado para dividir o tempo de cálculo de forma justa entre os membros do grupo.

Uma propriedade notável do CFS é sua benignidade em relação a processos intensivos em I/O. Como esses processos frequentemente bloqueiam e consomem menos tempo de CPU, eles tendem a permanecer à esquerda na árvore vermelho-preta e são selecionados preferencialmente quando estão prontos para executar. Isso leva a uma boa capacidade de resposta do sistema em cargas de trabalho intensivas em I/O.

:::quiz{src="02-13-prioritaeten-und-gruppen-im-cfs.quiz.json"}:::