---
title: Confiabilidade de sistemas de arquivos
chapter: 05-dateisysteme
lesson: 05-09-zuverlaessigkeit
order: 9
machine_translated: true
---
A confiabilidade dos sistemas de arquivos é um aspecto importante, uma vez que perdas ou corrupções de dados podem ter consequências graves para usuários e aplicações. Especialmente falhas inesperadas do sistema ou quedas de energia podem levar a inconsistências no sistema de arquivos, quando os dados no cache ainda não foram gravados na unidade de armazenamento. Para enfrentar esses desafios, foram desenvolvidos vários mecanismos de verificação e recuperação de consistência.

### Verificação e recuperação de consistência

A ideia básica da verificação de consistência consiste em comparar o estado atual do sistema de arquivos com o estado consistente esperado e intervir de forma corretiva em caso de desvios. Isso é feito tipicamente por meio de ferramentas especiais, adaptadas à respectiva estrutura do sistema de arquivos. Exemplos são `scandisk` para sistemas de arquivos FAT, `chkdsk` para NTFS e `fsck` para sistemas baseados em Unix.

Essas ferramentas realizam uma série de verificações para detectar e corrigir diferentes tipos de inconsistências. Entre os problemas mais comuns estão:

- Blocos perdidos, que não estão marcados nem como ocupados nem como livres
- Blocos alocados duas vezes, que foram erroneamente atribuídos a vários arquivos
- Inconsistências nas estruturas de diretórios
- Atributos de arquivo ou metadados defeituosos

Algumas ferramentas também verificam os blocos de dados, calculando somas de verificação e comparando-as com somas de verificação armazenadas nos metadados. Isso é bastante sensato, pois as superfícies dos discos em discos rígidos mecânicos desenvolvem, com o tempo, defeitos de superfície. Esses defeitos fazem com que blocos individuais do disco não possam mais ser lidos. Como os dados úteis (ou seja, os blocos de dados) representam uma parcela muito maior dos dados totais do que os metadados do sistema de arquivos, é mais provável que esses erros ocorram primeiro nos dados úteis, que não seriam perceptíveis na verificação de consistência descrita acima.

Também os Solid State Disks (SSDs) envelhecem com o tempo, de modo que os blocos de dados se tornam cada vez mais difíceis de ler com o passar do tempo. Sistemas de arquivos atuais, como ZFS ou btrfs, armazenam portanto fundamentalmente somas de verificação para todos os blocos de dados, de modo que esses erros sejam pelo menos detectados (mesmo que ainda não corrigidos).

:::quiz{src="05-09-zuverlaessigkeit.quiz.json"}:::