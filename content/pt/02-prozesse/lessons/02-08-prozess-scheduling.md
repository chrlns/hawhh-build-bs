---
title: Escalonamento de processos (scheduling)
chapter: 02-prozesse
lesson: 02-08-prozess-scheduling
order: 8
machine_translated: true
---
O escalonamento (scheduling) de processos é uma tarefa importante dos sistemas operacionais, que visa dividir os recursos disponíveis, especialmente o tempo de CPU, de forma eficiente entre processos concorrentes. O escalonador de processos é a componente do sistema operacional que decide qual processo recebe a CPU quando e por quanto tempo. Essas decisões têm grande influência no desempenho geral e na eficiência do sistema.

Os objetivos do escalonamento (scheduling) de processos variam conforme o tipo do sistema:

- Para todos os sistemas: justiça (fairness), aplicação de políticas (policy enforcement) e balanceamento
- Para sistemas de processamento em lote: maximização da vazão (throughput) e minimização do tempo de retorno (turnaround)
- Para sistemas interativos: minimização do tempo de resposta e garantia de proporcionalidade
- Para sistemas de tempo real: cumprimento de prazos (deadlines) e previsibilidade

É importante observar que, conforme o «No Free Lunch Theorem» (Wolpert/Macready 1997), não existe um algoritmo de escalonamento universalmente ótimo, adequado igualmente a todos os casos de aplicação. Portanto, as estratégias de escalonamento devem ser adaptadas aos requisitos específicos do sistema respectivo.

### Algoritmos de escalonamento

Nesta seção, examinamos alguns algoritmos de escalonamento simples (ou até históricos) para termos uma ideia de como os algoritmos funcionam e quais problemas fundamentais eles devem resolver.

#### First-Come First-Served (FCFS)

O algoritmo FCFS é um algoritmo de escalonamento simples e não preemptivo. Os processos são simplesmente processados na ordem de sua chegada na fila de prontos (warteschlange, fila de processos prontos para executar). As pessoas conhecem esse algoritmo do dia a dia, por exemplo, ao esperar na fila do caixa no supermercado. Embora o FCFS seja fácil de implementar, ele tem a desvantagem de que mesmo processos de curta duração podem ter de esperar muito para sua execução se estiverem atrás de um processo longo na fila. Isso pode levar a um uso ineficiente da CPU, especialmente quando processos intensivos em I/O seguem processos intensivos em CPU, pois no tempo em que o processo intensivo em I/O aguarda hardware, outro processo poderia estar calculando. Portanto, não apenas a vazão (throughput) geral do tempo de cálculo é subótima; também os outros recursos de hardware não são utilizados de forma ótima.

#### Shortest Job First (SJF)

SJF é um algoritmo não preemptivo que seleciona como próximo o processo com o tempo de execução esperado mais curto. Essa abordagem minimiza o tempo de espera médio para um dado conjunto de processos. Contudo, o SJF pressupõe que os tempos de execução dos processos sejam conhecidos antecipadamente, o que na prática frequentemente não é o caso (tipicamente apenas em sistemas de processamento em lote, como grandes computadores; em sistemas de tempo real, usa-se em vez disso a variante preemptiva Shortest Remaining Time Next, ver a próxima lição). Além disso, existe o risco de que processos com tempo de execução longo passem por inanição (starvation) se constantemente chegarem jobs mais curtos. O SJF sozinho é, portanto, quase nunca prático, a menos que regras, por exemplo, limitem o tempo de espera máximo.

:::image{src="../media/scheduling-gantt.svg" alt="Diagrama de Gantt: FCFS com longa espera no efeito comboio em comparação com SJF com jobs curtos primeiro" caption="Por que o SJF resulta em um tempo de espera médio menor do que o FCFS (valores de exemplo)"}:::

:::quiz{src="02-08-prozess-scheduling.quiz.json"}:::