---
title: Layout típico de processo na memória principal
chapter: 02-prozesse
lesson: 02-02-typisches-prozesslayout-im-hauptspeicher
order: 2
machine_translated: true
---
### Layout típico de processo na memória principal

A cada processo é atribuído um espaço de endereços na memória principal. Tipicamente, trata-se de um *espaço de endereços virtual* (ver a seção Memória virtual), que prevê para cada processo um espaço de endereços próprio e completo. O layout de um processo na memória principal segue usualmente uma determinada estrutura, que compreende vários segmentos.

Essa segmentação serve ao gerenciamento eficiente da memória do processo e apoia conceitos importantes como proteção de dados e isolamento de memória entre diferentes processos. Detalharemos o gerenciamento de memória no capítulo sobre gerenciamento de memória.

Um layout típico de processo consiste nos seguintes segmentos:

- Código de programa (segmento de texto/código): Contém as instruções executáveis do programa, protegido contra escrita, mas com memória executável
- Dados (segmento de dados): Contém variáveis globais e dados estáticos, inicializados e não inicializados (segmento BSS)
- Heap (segmento heap): Área para memória alocada dinamicamente em tempo de execução (`malloc()` e `free()`)
- Stack (segmento de pilha): Armazena variáveis locais, parâmetros de chamada e de função e endereços de retorno, bem como argumentos de programa e variáveis de ambiente
- Regiões mapeadas em memória (Memory-mapped Regions): Áreas nas quais, por exemplo, arquivos grandes ou funções de bibliotecas podem ser mapeados

A área do código de programa é em regra protegida contra escrita, enquanto os outros segmentos são tanto legíveis quanto graváveis. Adicionalmente, os segmentos podem, dependendo da arquitetura do processador, estar marcados como executáveis ou não executáveis. Isso pode aumentar a segurança, pois código inserido de má-fé no stack, por exemplo, não pode ser executado (ver o capítulo [Aspectos de segurança](../../pages/07-sicherheitsaspekte/07-01-bedrohungen-grundlagen.html)).

O heap cresce em algumas arquiteturas de endereços baixos para altos, enquanto o stack cresce em direção oposta (ver a figura Layout típico de memória para programas em C).

:::image{src="../media/prozesslayout.svg" alt="Layout de processo simplificado: pilha no topo, heap, dados, código de programa na base" caption="Imagem de visão geral simplificada do layout de processo"}:::

:::image{src="images/Memory-Layout-of-C-Program.png" alt="Layout típico de memória para programas em C (Fonte: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)" caption="Layout típico de memória para programas em C (Fonte: https://www.geeksforgeeks.org/c/memory-layout-of-c-program/)"}:::

### Implementação de processos: tabela de processos / bloco de controle de processo (PCB)

O gerenciamento de processos pelo sistema operacional é feito por meio de estruturas de dados especiais, especialmente da tabela de processos e do bloco de controle de processo (PCB). A tabela de processos contém, para cada processo ativo, uma entrada que remete ao PCB correspondente. O bloco de controle de processo é uma estrutura de dados complexa, que armazena todas as informações relevantes sobre um processo.

Em um sistema Unix típico, o PCB contém, entre outros, os seguintes campos:

- ID do processo (PID), PID do processo pai (PPID), ID do usuário (UID), ID do grupo (GID)
- Estado do processo (Running, Ready, Blocked etc.) e prioridade
- Gerenciamento de memória (ponteiros para os segmentos de texto, dados e pilha, tabelas de páginas)
- Gerenciamento de arquivos (tabela de descritores de arquivos, diretório de trabalho, diretório raiz)
- Informações de contexto (conteúdo dos registradores da última troca de contexto, contador de programa, ponteiro de pilha, estado da FPU)
- Informações de escalonamento (scheduling) (quantum de tempo, último tempo de execução, tempo de CPU)
- Tratamento de sinais (máscaras de sinal, sinais pendentes)
- ID do grupo de processos
- Informações de contabilização (accounting) (tempo de CPU, tempo real, tempos dos processos filhos)

:::quiz{src="02-02-typisches-prozesslayout-im-hauptspeicher.quiz.json"}:::