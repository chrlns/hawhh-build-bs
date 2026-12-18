---
title: Fundamentos
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
machine_translated: true
---
## Visão geral

Os sistemas de arquivos constituem a interface entre a concepção abstrata de dados em programas de aplicação e o armazenamento físico em unidades de armazenamento. Eles permitem a organização eficiente, o armazenamento e o acesso aos dados, ocultando ao mesmo tempo a complexidade das estruturas de hardware subjacentes para o usuário e para as aplicações.

Neste capítulo, vamos examinar em detalhe os conceitos fundamentais e as técnicas de implementação de sistemas de arquivos. Começamos com uma análise dos elementos básicos - arquivos e diretórios - e das operações que podem ser executadas sobre eles. Em seguida, dedicamo-nos aos diferentes métodos de organização de dados em mídias de armazenamento, incluindo os conceitos de alocação contígua, listas encadeadas e estruturas baseadas em índice, como os i-nodes.

Um foco especial recai sobre a implementação de sistemas de arquivos (simples), nos quais examinamos princípios e propriedades fundamentais, por exemplo o layout de sistemas de arquivos típicos, a importância do tamanho do bloco e o papel do Master Boot Record e das partições.

Para ilustrar os conceitos teóricos, vamos examinar detalhadamente dois exemplos concretos de sistemas de arquivos: o sistema de arquivos UNIX-V7, de importância histórica, e o sistema de arquivos Linux ext2, um pouco mais moderno (mas já envelhecido). Esses exemplos nos ajudarão a compreender a aplicação prática dos princípios discutidos.

Por fim, dedicamo-nos à questão da confiabilidade dos sistemas de arquivos. Examinamos métodos de verificação e recuperação de consistência, especialmente a ferramenta fsck, e discutimos como os sistemas de arquivos lidam com potenciais inconsistências que podem surgir devido a falhas do sistema ou defeitos de hardware.

### Arquivos e diretórios

Os sistemas de arquivos formam a base para o armazenamento persistente de dados nos sistemas operacionais modernos. Eles organizam informações na forma de arquivos, que podem ser considerados como unidades lógicas de dados. Os arquivos servem tanto como fonte de dados para aplicações quanto como armazenamento de longo prazo para dados de aplicativos. Para permitir um gerenciamento eficiente, os arquivos são organizados em diretórios, que formam uma estrutura hierárquica.

Um diretório, também chamado de «Directory» ou pasta, cumpre várias funções importantes. Ele estabelece uma relação entre nomes de arquivos e os arquivos correspondentes e contém uma lista de todos os nomes de arquivos, bem como as informações de gerenciamento correspondentes. essas informações incluem tipicamente os atributos tamanho, data de gravação, status, possivelmente o tipo de arquivo, além dos direitos de propriedade e de acesso. Os diretórios em si também são arquivos especiais que, na maioria dos sistemas de arquivos, fazem parte de uma estrutura de árvore hierárquica.

A nomeação de arquivos segue geralmente um esquema em que um nome de arquivo consiste em um nome e uma extensão, embora isso não seja obrigatório. Para identificar mais precisamente o tipo de arquivo, são frequentemente utilizados MIME types. Os arquivos podem apresentar diferentes tipos, sendo a forma mais fundamental um fluxo de bytes.

Nos sistemas operacionais UNIX, arquivos de dispositivo especiais também são uma forma comum de tornar o hardware disponível no modo usuário; por exemplo, unidades de armazenamento como discos rígidos também podem ser acessados como *um* arquivo. No capítulo [Entrada/saída](../../pages/06-eingabeausgabe/06-01-io-hardware.html) este aspecto é tratado mais detalhadamente.

:::quiz{src="05-01-grundlagen.quiz.json"}:::