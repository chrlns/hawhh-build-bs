---
title: Unidades de armazenamento e conceito de bloco
chapter: 05-dateisysteme
lesson: 05-03-datentraeger-und-blockkonzept
order: 3
machine_translated: true
---
### Unidades de armazenamento e conceito de bloco

Os sistemas de arquivos são implementados em unidades de armazenamento físicas, como discos rígidos, SSDs, pendrives USB ou cartões de memória. Essas unidades de armazenamento disponibilizam normalmente uma área de memória linear, que é dividida em blocos. Um bloco (às vezes também chamado de setor) é a menor unidade endereçável e tem tipicamente um tamanho de 512 bytes ou 4 kilobytes. A endereçamento é feito linearmente por números de bloco.

Os sistemas de arquivos também usam frequentemente blocos como menor unidade de organização, que correspondem a um bloco físico ou a um múltiplo de um bloco físico na unidade de armazenamento. Esses blocos também são chamados de blocos *lógicos*.

A escolha do tamanho do bloco lógico é um aspecto importante na implementação de um sistema de arquivos. Um tamanho de bloco muito grande pode levar a desperdício de espaço em arquivos pequenos, enquanto um tamanho de bloco muito pequeno causa alto esforço de gerenciamento, especialmente em arquivos grandes. Tamanhos de bloco típicos variam de 1 KiB (UNIX clássico) até 64 KiB (MS-DOS/Windows), sendo 4 KiB um tamanho padrão frequentemente utilizado.

Para organizar arquivos de forma eficiente nas unidades de armazenamento, os sistemas de arquivos utilizam diferentes métodos de alocação. Isso inclui a alocação contígua, a alocação por meio de lista encadeada e o uso de tabelas de alocação de arquivos (FAT) ou i-nodes. Esses métodos permitem que o sistema operacional mapeie a estrutura lógica de arquivos e diretórios sobre a estrutura física dos blocos das unidades de armazenamento.

A implementação de um sistema de arquivos também inclui estruturas especiais, como o Master Boot Record (MBR), as partições e o superblock. O MBR contém informações importantes sobre a inicialização (boot) do sistema e o particionamento da unidade de armazenamento. Cada partição pode abrigar um sistema de arquivos próprio, o que permite flexibilidade na organização dos dados. O superblock de um sistema de arquivos contém informações críticas sobre sua estrutura e propriedades. Frequentemente, os sistemas de arquivos armazenam cópias do superblock em diferentes locais do sistema de arquivos para poder reconstruir o sistema de arquivos em caso de defeitos de hardware, como erros de superfície em discos rígidos.

:::quiz{src="05-03-datentraeger-und-blockkonzept.quiz.json"}:::