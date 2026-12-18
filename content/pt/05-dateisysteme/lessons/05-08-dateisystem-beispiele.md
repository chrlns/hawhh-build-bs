---
title: Exemplos de sistemas de arquivos
chapter: 05-dateisysteme
lesson: 05-08-dateisystem-beispiele
order: 8
machine_translated: true
---
O desenvolvimento de sistemas de arquivos levou, ao longo do tempo, a várias implementações, cada uma com vantagens e desvantagens específicas. Dois exemplos que lançaram as bases dos sistemas de arquivos modernos são o sistema de arquivos UNIX-V7 e o sistema de arquivos Linux ext2.

### Sistema de arquivos UNIX-V7

O sistema de arquivos UNIX-V7, introduzido em 1979, definiu princípios fundamentais que ainda hoje são aplicados em muitos sistemas de arquivos modernos. Ele destaca-se pelas seguintes características principais:

- Arquivos orientados a bytes (streams), gerenciados por meio de i-nodes
- Estrutura de partição com bloco de boot, superblock, tabela de i-nodes e área de blocos de dados
- Uso de i-nodes para armazenamento de informações de arquivos

Um conceito central do sistema de arquivos UNIX-V7 é o uso de i-nodes. Cada i-node contém os atributos de um arquivo, bem como ponteiros para os blocos de dados correspondentes. Para arquivos pequenos, os primeiros m blocos de disco (tipicamente 10 ou 12) são referenciados diretamente no i-node. Para arquivos maiores, são usados blocos indiretos, que apontam para outras tabelas de ponteiros e assim permitem o gerenciamento de arquivos mais extensos.

*[em andamento]*

Uma propriedade notável do sistema de arquivos UNIX-V7 é a possibilidade de montar («mount») cada partição (cada sistema de arquivos) em qualquer lugar da hierarquia de diretórios. Isso permite uma organização flexível do sistema de arquivos total através de várias unidades de armazenamento físicas.

A busca por um arquivo, por exemplo `/usr/ast/mbox`, é feita de forma passo a passo pela travessia da estrutura de diretórios, onde cada passo exige um acesso ao i-node e possivelmente vários acessos a blocos de dados.

### Sistema de arquivos Linux ext2

O Second Extended Filesystem (ext2) foi desenvolvido como sucessor do Extended Filesystem (ext) para Linux e constituiu por muito tempo o sistema de arquivos padrão para muitas distribuições Linux. Ele se baseia nos princípios do sistema de arquivos UNIX-V7, mas introduz melhorias para aumentar a escalabilidade e suportar sistemas de arquivos e arquivos maiores.

O ext2 organiza a unidade de armazenamento em grupos de blocos, o que facilita o gerenciamento de sistemas de arquivos grandes e melhora o desempenho, armazenando dados e metadados relacionados mais próximos entre si.

*[em andamento]*

Cada grupo de blocos contém uma cópia do superblock e dos descritores de grupo, seguidos pelo bitmap de blocos, bitmap de i-nodes, tabela de i-nodes e os blocos de dados.

O ext2 amplia o conceito de i-node introduzindo campos adicionais para atributos estendidos e listas de controle de acesso (ACLs). Isso permite um controle mais refinado sobre os direitos de acesso a arquivos e suporta requisitos modernos de segurança.

Outra vantagem do ext2 é sua robustez diante de falhas do sistema. Embora ele não implemente journaling (isso só foi introduzido com o sucessor ext3), ele oferece ferramentas como `e2fsck` para verificação e reparo do sistema de arquivos após falhas inesperadas do sistema.

### Zettabyte File System (ZFS)

*[em andamento]*