---
title: Introdução e fundamentos
chapter: 03-synchronisation
lesson: 03-01-grundlagen
order: 1
machine_translated: true
---
## Visão geral

Nos sistemas operacionais modernos, muitos processos são executados simultaneamente e competem por recursos compartilhados. Essa concorrência traz desafios significativos: Como pode ser regulado o acesso a recursos compartilhados? Como evitar problemas que podem surgir do acesso simultâneo? E o que fazer quando ocorrem conflitos?

Este capítulo trata dos conceitos e mecanismos fundamentais de sincronização de processos e threads, bem como do problema dos impasses (deadlocks). Começamos com uma introdução à problemática e analisamos conceitos básicos como seções críticas e condições de corrida (race conditions). Em seguida, examinamos várias abordagens de solução, desde técnicas simples como espera ativa até conceitos avançados como semáforos, barreiras e monitores.

Um foco especial recai na implementação prática desses conceitos em sistemas operacionais reais. Vamos considerar tanto os mecanismos de sincronização de sistemas baseados em UNIX quanto os do Windows. Abordaremos implementações específicas como sinais, pipes, shared memory e filas de mensagens (message queues).

Por fim, dedicamos o tema dos deadlocks. Vamos examinar como os impasses surgem, quais condições precisam estar satisfeitas para isso e quais estratégias existem para impedir, evitar ou corrigir deadlocks.

Nos sistemas operacionais modernos, a gestão de processos e threads concorrentes é um desafio central. A necessidade de sincronização decorre do fato de que vários processos ou threads competem simultaneamente por recursos compartilhados ou precisam colaborar de forma coordenada. Isso leva a cenários complexos, nos quais é necessário garantir a ordem correta das operações e o acesso exclusivo a dados compartilhados.

Os principais problemas abordados por mecanismos de sincronização são:

- Exclusão mútua (mutual exclusion): garantir que apenas um processo ou thread acesse um recurso compartilhado em cada instante de tempo.
- Controle de sequência em dependências: assegurar que operações específicas sejam executadas em uma ordem predefinida.
- Comunicação entre processos: permitir a troca controlada de dados entre processos ou threads.

O desafio consiste em resolver esses problemas de forma eficiente, sem prejudicar o desempenho do sistema nem causar efeitos indesejados como deadlocks ou livelocks.

### Seções críticas

Uma seção crítica (critical section) é uma área de código em que um processo ou thread acessa recursos compartilhados. Para preservar a integridade dos dados e evitar inconsistências, é necessário garantir que, em cada instante de tempo, no máximo um processo se encontre em uma seção crítica.

:::image{src="../media/kritischer-abschnitt.svg" alt="Três processos acessam uma seção crítica através de um ponto de sincronização" caption="Seção crítica: a sincronização garante que apenas um processo acesse ao mesmo tempo"}:::

:::quiz{src="03-01-grundlagen.quiz.json"}:::