---
title: Cálculo de endereços
chapter: 04-speicherverwaltung
lesson: 04-02-adressberechnung
order: 2
machine_translated: true
---
### Cálculo de endereços

No cálculo de endereços, distingue-se entre endereços lógicos (virtuais) e endereços físicos. Endereços lógicos são referências a locais de memória sem que seu endereço real na memória principal seja conhecido. Uma tradução para endereços físicos deve ser feita pelo sistema (sistema operacional ou hardware). Endereços físicos, por outro lado, são os endereços absolutos dos locais de memória na memória principal real.

A conversão dinâmica de endereços em tempo de execução é uma tarefa central da Memory Management Unit (MMU). Na maioria dos sistemas computacionais, a MMU já é parte da CPU. Ela mapeia endereços lógicos para endereços reais na memória principal.

Um método *histórico* de conversão de endereços utilizava registradores de base e de limite (base e limit). O registrador de base contém o endereço inicial da área de memória do processo. O endereço real é calculado somando o valor do registrador de base ao endereço lógico. O registrador de limite define o endereço final da área de memória do processo e serve para verificar violações de proteção.

O processo de compilar, linkar e carregar um programa na memória principal esclarece os diferentes níveis do cálculo de endereços. O compiler gera inicialmente endereços lógicos para os módulos individuais do programa. O linker une esses módulos e gera um espaço de endereços lógico unificado. Somente no carregamento do programa os endereços lógicos são mapeados para endereços reais na memória principal mediante o ajuste do registrador de base.

Esses métodos relativamente simples foram substituídos pelo conceito de memória virtual.

### Métodos simples de atribuição e liberação de memória

Existem diferentes métodos (em parte históricos) para atribuição e liberação de memória principal. Na particionamento fixo, a memória principal é dividida em um número fixo de partições. Cada processo ocupa exatamente uma partição. Isso permite um gerenciamento simples, mas frequentemente leva a um uso ineficiente da memória devido a fragmentação interna. Existem variantes com tamanho de partição uniforme ou não uniforme.

O particionamento dinâmico é mais flexível. Aqui, as partições são ajustadas aos processos em número e tamanho variáveis. Isso permite um uso mais eficiente da memória, mas requer algoritmos de gerenciamento mais complexos. Estratégias importantes de posicionamento são First-Fit (primeira partição adequada), Next-Fit (próxima partição adequada a partir da última atribuição) e Best-Fit (partição com menor fragmentação).

*[em andamento]*

### Aspectos de implementação

Na implementação do gerenciamento de memória, são empregadas várias técnicas. Uma possibilidade é o uso de bitmap, em que cada unidade de memória é associada a um bit que indica o estado de ocupação. Isso permite uma representação compacta, mas dificulta a busca por áreas livres contíguas.

Uma implementação alternativa utiliza listas encadeadas («listas de áreas livres»). Aqui, em uma lista duplamente encadeada, são armazenados o endereço inicial e o comprimento de cada área de memória livre. Isso facilita o gerenciamento de áreas livres contíguas, mas exige mais esforço de gerenciamento em caso de alterações.

*[em andamento]*

Um aspecto importante do gerenciamento de memória é a descarregada (swapping out) de processos. Como nem todos os processos podem ser mantidos simultaneamente na memória principal, é necessário implementar mecanismos para a descarregada temporária para armazenamento secundário (swapping).

O método mais avançado (e hoje o mais utilizado) é a memória virtual, que permite uma divisão e uma descarregada automáticas de partes do processo, transparentes para o programador.