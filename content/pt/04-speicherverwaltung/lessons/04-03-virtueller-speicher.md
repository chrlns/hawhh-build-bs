---
title: Memória virtual
chapter: 04-speicherverwaltung
lesson: 04-03-virtueller-speicher
order: 3
machine_translated: true
---
A memória virtual é um conceito importante dos sistemas operacionais modernos, que oferece uma abstração da memória principal física. Ela permite executar programas maiores do que a memória principal física disponível, desacoplando o espaço de endereços de um processo do armazenamento físico. O princípio básico consiste em manter na memória principal apenas as partes atualmente necessárias de um programa e armazenar o restante em uma mídia de armazenamento secundária, tipicamente o SSD/disco rígido.

As principais vantagens da memória virtual são:

- Espaços de endereços maiores: os programas podem usar um espaço de endereços maior do que o fisicamente existente.
- Programação simplificada: os desenvolvedores não precisam se preocupar com o gerenciamento da limitada memória física.
- Multitarefa melhorada: mais processos podem ser mantidos simultaneamente na memória.
- Proteção: cada processo recebe um espaço de endereços virtual próprio, o que melhora o isolamento e, com ele, a segurança.

A implementação da memória virtual baseia-se na divisão da memória em pequenas unidades que podem ser trocadas entre a memória principal e o armazenamento secundário. As duas principais abordagens para isso são o paging e a segmentação, sendo que o paging domina nos sistemas modernos devido à sua flexibilidade e eficiência.

### Paging

O paging é um método de gerenciamento de memória em que a memória virtual e a memória física são divididas em blocos de igual tamanho. Esses blocos são denominados «páginas» (pages) na memória virtual e «quadros de página» (page frames) na memória física. Tamanhos típicos de página são 4 KiB, 8 KiB ou 16 KiB, podendo sistemas modernos suportar também páginas maiores.

O sistema de paging gerencia a atribuição de páginas virtuais a quadros de página físicos. Quando um processo acessa um endereço virtual que não está na memória principal, ocorre uma falta de página (page fault). O sistema operacional então carrega a página necessária do disco rígido para a memória principal, possivelmente expulsando (evicting) outra página dela.

#### Mapeamento de endereços virtuais em endereços reais

O mapeamento de endereços virtuais em endereços físicos é um aspecto essencial do sistema de paging. Um endereço virtual consiste em duas partes:

- Número de página: identifica a página virtual
- Offset: posição dentro da página

A conversão é feita em várias etapas:

1. Extração do número de página do endereço virtual
2. Consulta do número de quadro de página correspondente na tabela de páginas
3. Combinação do número de quadro de página com o offset para formar o endereço físico

:::image{src="../media/paging-adressuebersetzung.svg" alt="Esquema da tradução de endereços no paging: endereço virtual em número de página e offset, consulta na tabela de páginas, combinação para o endereço físico" caption="Tradução de endereços no paging: número de página por meio da tabela de páginas, offset transferido sem alteração"}:::

*[em andamento]*