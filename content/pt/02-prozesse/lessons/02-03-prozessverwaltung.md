---
title: Estados e gerenciamento de processos
chapter: 02-prozesse
lesson: 02-03-prozessverwaltung
order: 3
machine_translated: true
---
### Pseudo-paralelismo

Em sistemas operacionais modernos, a ilusão de paralelismo é criada por um conceito chamado pseudo-paralelismo ou multiprogramação. Esse conceito permite executar vários processos aparentemente ao mesmo tempo, mesmo quando apenas um único processador está disponível. Embora hoje em geral existam vários núcleos de CPU disponíveis, tipicamente o número de processos é muito maior que o número de núcleos de CPU. Portanto, há vários processos simultaneamente na memória principal, competindo pelos recursos disponíveis, especialmente pelo tempo de CPU. O sistema operacional realiza uma troca regular do processo ativo, na qual, a cada troca, os conteúdos dos registradores, ou seja, o contexto do processo, são salvos. Esse procedimento é chamado de troca de contexto (context switch). A atribuição da CPU a um processo é feita por uma componente especial do sistema operacional, o chamado escalonador (scheduler). O pseudo-paralelismo é alcançado pela troca rápida entre os processos, que em geral não é perceptível para o usuário ($< 50$ ms). Isso melhora o desempenho percebido do sistema à custa da eficiência geral, pois tempo de CPU é necessário no escalonador.

### Estados dos processos

Durante sua duração de vida, um processo atravessa vários estados.

Os estados fundamentais que um processo pode assumir são:

- Pronto (Ready): O processo está pronto para executar e aguarda para ser atribuído à CPU pelo escalonador.
- Executando (Running): O processo está atualmente sendo executado pela CPU.
- Bloqueado (Waiting): O processo aguarda por um evento, por exemplo, a conclusão de uma operação de I/O.

Além desses estados principais, existem ainda os estados «Criado» (na criação do processo) e «Terminado» (no encerramento do processo). A transição entre esses estados é controlada pelo sistema operacional e baseia-se em decisões de escalonamento (scheduling) e eventos do sistema. Um processo no estado «Pronto» pode ser selecionado pelo escalonador e levado ao estado «Executando». Um processo executando pode ser novamente levado ao estado «Pronto» pelo esgotamento de sua fatia de tempo (preempção, Preemption) ou passar ao estado «Bloqueado» por meio de uma operação bloqueante. Assim que o evento esperado ocorre, um processo bloqueado volta ao estado «Pronto».

:::image{src="../media/prozess-zustandsdiagramm.svg" alt="Diagrama de estados: Novo, Pronto, Executando, Bloqueado, Encerrado, com transições" caption="O modelo de estados de um processo em visão geral"}:::

### Criação de processos

A criação de novos processos ocorre constantemente nos sistemas operacionais e por vários motivos. Entre os principais motivos estão a inicialização (boot) do sistema, na qual processos iniciais como processos de primeiro plano para interações com o usuário e processos de segundo plano (daemons ou serviços) são iniciados. Outras ocasiões são chamadas de sistema (chamadas de sistema) por processos em execução, solicitações de usuários pela inicialização de programas e a iniciação de trabalhos em lote (batch jobs) em sistemas de processamento em lote. A implementação da criação de processos é em regra feita por meio de uma chamada de sistema.

:::quiz{src="02-03-prozessverwaltung.quiz.json"}:::