---
title: Tabelas de páginas e sua implementação
chapter: 04-speicherverwaltung
lesson: 04-04-seitentabellen-und-ihre-implementierung
order: 4
machine_translated: true
---
#### Tabelas de páginas e sua implementação

As tabelas de páginas são estruturas de dados centrais no sistema de paging. Elas armazenam a correspondência entre números de páginas virtuais e números de quadros de página físicos. Cada processo possui uma tabela de páginas *própria*, que é gerenciada pelo sistema operacional. Uma entrada na tabela de páginas contém tipicamente:

- Número do quadro de página
- Bit de validade (valid bit): indica se a página está na memória principal
- Direitos de acesso (read, write, execute)
- Bit de referência: é definido quando a página é acessada
- Bit de modificação (dirty bit): indica se a página foi alterada

A implementação de tabelas de páginas não é tão simples, pois em espaços de endereços grandes elas podem se tornar muito extensas. Várias técnicas são empregadas para lidar com esse problema:

- Tabelas de páginas multiníveis
- Tabelas de páginas invertidas
- Técnicas de hashing

#### Tabelas de páginas multiníveis

As tabelas de páginas multiníveis são uma solução para o problema das grandes tabelas de páginas em espaços de endereços virtuais extensos. Em vez de uma única tabela grande, são usadas várias tabelas menores, organizadas hierarquicamente.

Em um sistema de dois níveis, por exemplo:

- O endereço virtual é dividido em três partes: índice externo, índice interno e offset.
- O índice externo aponta para uma entrada na tabela de páginas de primeiro nível.
- Essa entrada indica uma tabela de páginas de segundo nível.
- O índice interno seleciona nessa tabela uma entrada que aponta para o quadro de página real.

Essa abordagem economiza espaço de memória, pois nem todas as tabelas do segundo nível precisam ser mantidas permanentemente na memória. Ela aumenta, porém, a complexidade e potencialmente o tempo para a tradução de endereços.

#### Tabelas de páginas invertidas

As tabelas de páginas invertidas oferecem uma abordagem alternativa para gerenciar as atribuições de páginas, especialmente para espaços de endereços virtuais muito grandes. Ao contrário das tabelas de páginas convencionais, que têm uma entrada para cada página virtual, uma tabela de páginas invertida contém uma entrada para cada quadro de página físico.

Cada entrada em uma tabela de páginas invertida armazena:

- O número da página virtual
- A ID do processo do proprietário
- Informações de gerenciamento adicionais

A vantagem dessa abordagem é que o tamanho da tabela é proporcional à memória física e não ao espaço de endereços virtual. O desafio, porém, está na busca pela entrada correta, já que a tabela não pode mais ser indexada diretamente pelo endereço virtual. Tipicamente, são usadas técnicas de hashing para melhorar a eficiência da busca.

:::quiz{src="04-04-seitentabellen-und-ihre-implementierung.quiz.json"}:::