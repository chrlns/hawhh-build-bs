---
title: Fundamentos
chapter: 04-speicherverwaltung
lesson: 04-01-grundlagen
order: 1
machine_translated: true
---
## Visão geral

O gerenciamento eficiente da memória principal, o recurso mais importante após o processador, é uma tarefa importante de um sistema operacional. Neste capítulo, dedicaremos nossa atenção em profundidade aos conceitos e às técnicas do gerenciamento de memória em sistemas operacionais modernos.

Começamos com os requisitos fundamentais do gerenciamento da memória principal e examinamos diferentes métodos de cálculo de endereços. Ao fazê-lo, veremos como evoluíram os conceitos de endereços lógicos e físicos e qual é o papel da Memory Management Unit (MMU) na conversão de endereços.

Um foco do capítulo está no conceito de memória virtual, que permite executar programas maiores do que a memória principal física disponível. Vamos examinar o método de paging em detalhes, incluindo o funcionamento das tabelas de páginas e do Translation Lookaside Buffer (TLB).

Dedicaremos atenção especial às diferentes estratégias para o gerenciamento da memória virtual, especialmente às estratégias de substituição e de atribuição de memória. Discutiremos como essas estratégias afetam o desempenho do sistema e como fenômenos como o thrashing podem ser evitados.

Por fim, lançaremos um olhar sobre a implementação prática do gerenciamento de memória em sistemas operacionais comuns, como Unix e Windows.

### Thrashing

Thrashing é um estado em que um sistema passa a maior parte de seu tempo apenas descarregando (swapping out) e recarregando (swapping in) páginas, em vez de realizar trabalho útil. Ele surge quando as quantidades de trabalho combinadas (working sets) de todos os processos ativos excedem a memória principal física: as faltas de página (page faults) aumentam, o sistema continua descarregando, as faltas de página aumentam novamente — um círculo vicioso. Os sintomas típicos são uma alta taxa de swapping com, ao mesmo tempo, baixa ocupação da CPU. Como contramedidas, há o load controlling (redução dos processos ativos, por exemplo, por suspensão) e o modelo de working set e o modelo de frequência de faltas de página (page-fault frequency), nos quais a taxa de faltas de página é observada e a atribuição de memória é ajustada de acordo com ela.

### Requisitos do gerenciamento da memória principal

O gerenciamento da memória principal em sistemas operacionais modernos deve atender a vários requisitos centrais. Uma tarefa essencial é a atribuição e a liberação automáticas de memória principal para processos. Isso livra o programador do gerenciamento manual de memória e aumenta a eficiência do uso da memória. Outro requisito importante é a deslocabilidade (relocação) do código de programa na memória principal. Isso permite um uso flexível da memória disponível, mas requer, porém, um cálculo dinâmico de endereços em tempo de execução.

O encapsulamento de cada processo por espaços de endereços separados também é essencial para garantir proteção e controle de acesso. Isso impede que processos acessem indevidamente a área de memória de outros processos. Por fim, o gerenciamento da memória principal também deve suportar a descarregada automática (swapping out) de processos. Isso permite manter no sistema, simultaneamente, mais processos do que a memória principal física disponível.

:::quiz{src="04-01-grundlagen.quiz.json"}:::