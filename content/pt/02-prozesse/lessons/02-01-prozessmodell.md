---
title: Modelo de processo
chapter: 02-prozesse
lesson: 02-01-prozessmodell
order: 1
machine_translated: true
---
## Visão geral

Processos são um conceito fundamental nos sistemas operacionais modernos e formam a base para a execução de programas, que é, em última análise, a principal tarefa dos sistemas de computador.

Começamos com uma análise do modelo de processo, que representa a abstração de um programa em execução. Em seguida, examinamos os diferentes estados que um processo pode atravessar durante seu ciclo de vida, bem como os mecanismos de criação de processos.

Um foco recai sobre o conceito de threads, que, como processos leves, permitem uma paralelização eficiente dentro de um processo.

A implementação de processos e threads em diferentes sistemas operacionais, especialmente em Unix/Linux e Windows, também é abordada. Isso nos dá uma visão dos aspectos práticos do gerenciamento de processos em sistemas reais.

Por fim, dedicamo-nos ao tema do escalonamento de processos. Apresentaremos vários algoritmos de escalonamento (scheduling) e avaliaremos sua adequação para diferentes cenários. Atenção especial é dada ao Completely Fair Scheduler (CFS), que é empregado em sistemas Linux modernos.

### Processo como abstração

Um processo representa uma abstração nos sistemas operacionais modernos. Ele pode ser definido como um programa em execução, ou seja, uma instância ativa de um programa que está rodando em um computador. Um programa, portanto, pode estar ativo em vários processos. Mais considerado, um processo é uma unidade à qual tempo de CPU pode ser atribuído e que é executada pelo processador.

Essa unidade de atividade pode ser caracterizada por vários componentes:

- um fluxo de execução, representado pelo contador de programa (Program Counter), que aponta para a instrução que está sendo (ou será a seguir) executada,
- um estado, que resulta do conteúdo dos registradores do processador e de várias tabelas do sistema,
- bem como recursos atribuídos, como tempo de CPU, memória de trabalho (memória principal) e arquivos abertos (recursos).

A abstração do processo permite que o sistema operacional execute vários programas quase em paralelo, dividindo dinamicamente os recursos disponíveis (especialmente a CPU) entre os processos ativos. Esta é a base para o conceito de multiprogramação.

:::quiz{src="02-01-prozessmodell.quiz.json"}:::