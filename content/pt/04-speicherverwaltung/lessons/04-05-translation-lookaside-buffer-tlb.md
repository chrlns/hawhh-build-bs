---
title: Translation Lookaside Buffer (TLB)
chapter: 04-speicherverwaltung
lesson: 04-05-translation-lookaside-buffer-tlb
order: 5
machine_translated: true
---
#### Translation Lookaside Buffer (TLB)

O Translation Lookaside Buffer (TLB) é um cache especial na Memory Management Unit (MMU), que armazena traduções recentemente usadas de endereços virtuais para físicos. O TLB acelera significativamente o processo de tradução de endereços, pois pode fornecer traduções frequentemente usadas sem acesso à tabela de páginas na memória principal.

O TLB funciona segundo o seguinte princípio:

1. Em uma tradução de endereço, primeiro se verifica no TLB.
2. Em um acerto de TLB (hit), o endereço físico é retornado diretamente.
3. Em uma falha de TLB (miss), a tabela de páginas é consultada e o TLB é atualizado.

A eficiência do TLB baseia-se no princípio da lokalidade, pois os programas tendem a acessar um número relativamente pequeno de páginas em curtos períodos de tempo.

:::image{src="../media/tlb-ablauf.svg" alt="Diagrama de fluxo: endereço virtual, acerto de TLB fornece o endereço físico diretamente, em caso de falha a tabela de páginas é consultada e o TLB é completado" caption="Tradução no TLB nos casos de acerto e de falha"}:::

### Estratégias de paging

#### Estratégias de substituição

As estratégias de substituição determinam qual página deve ser removida da memória principal quando há necessidade de espaço para uma nova página. O objetivo é minimizar a taxa de faltas de página. Algumas estratégias importantes são:

- FIFO (First-In-First-Out): a página mais antiga é substituída. Fácil de implementar, mas frequentemente não ótima.
- LRU (Least Recently Used): a página há mais tempo não utilizada é substituída. Teoricamente muito eficaz, mas trabalhosa de implementar.
- Algoritmo do relógio (clock): uma aproximação do LRU, mais fácil de implementar. Usa um «bit de referência» para cada página e simula um ponteiro de relógio que percorre as páginas.
- Random: seleção aleatória da página a ser substituída. Surpreendentemente eficaz na prática e fácil de implementar.

A escolha da estratégia de substituição tem influência significativa no desempenho do sistema e deve ser ajustada com cuidado aos requisitos e às características do sistema.

#### Estratégias de atribuição de memória

As estratégias de atribuição de memória tratam da questão de quantos quadros de página devem ser atribuídos a cada processo. Isso é um equilíbrio entre a maximização da multiprogramação e a minimização da taxa de faltas de página. Abordagens importantes são:

- Atribuição fixa: a cada processo é atribuída uma quantidade fixa de quadros de página. Simples, mas inflexível.
- Atribuição proporcional: a atribuição baseia-se no tamanho do processo. Mais justa, mas possivelmente não ótima para as necessidades reais.
- Modelo de working set: baseia-se na ideia de que um processo pode trabalhar de forma eficiente se seu «working set» (o conjunto das páginas atualmente necessárias) estiver na memória principal. A atribuição ajusta-se dinamicamente à necessidade do processo.
- Page Fault Frequency (PFF): ajusta a atribuição com base na taxa de faltas de página do processo. Se a taxa for muito alta, mais quadros de página são atribuídos; se for muito baixa, quadros de página são retirados.

Essas estratégias visam encontrar um equilíbrio ótimo entre os recursos do sistema e as necessidades dos processos, para maximizar o desempenho geral do sistema.

:::quiz{src="04-05-translation-lookaside-buffer-tlb.quiz.json"}:::