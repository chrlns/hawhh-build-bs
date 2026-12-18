---
title: Arquivos compartilhados
chapter: 05-dateisysteme
lesson: 05-06-geteilte-dateien
order: 6
machine_translated: true
---
O uso compartilhado de arquivos por vários usuários ou processos é um aspecto importante da funcionalidade de sistemas de arquivos. Isso é viabilizado por vários mecanismos, como *hard links* e *soft links*, bem como sistemas de arquivos virtuais.

### Hard links e soft links

Links são um conceito em sistemas de arquivos baseados em Unix que permite acessar um arquivo sob diferentes nomes ou de diferentes locais no sistema de arquivos. Existem dois tipos principais de links: hard links e soft links (também conhecidos como links simbólicos).

Hard links representam referências diretas para os dados físicos de um arquivo. Tecnicamente, um hard link é uma entrada de diretório adicional que aponta para o mesmo i-node que o arquivo original. Isso significa que vários nomes de arquivo podem de fato representar o mesmo arquivo. Hard links têm algumas propriedades importantes:

- Eles só podem ser criados dentro do mesmo sistema de arquivos.
- O arquivo original permanece existente enquanto pelo menos um hard link apontar para ele.
- Alterações no arquivo feitas por meio de um hard link são imediatamente visíveis para todos os outros hard links.
- Hard links não podem apontar para diretórios.

Soft links, por outro lado, são arquivos autônomos que contêm apenas o caminho para outro arquivo ou diretório. Eles assemelham-se, em seu modo de funcionamento, aos atalhos em sistemas Windows. Soft links oferecem mais flexibilidade:

- Eles podem ser criados através de fronteiras de sistemas de arquivos.
- Eles podem apontar para diretórios.
- Se o arquivo de destino for excluído, o soft link se torna inválido («dangling link»).

A criação de links é feita em sistemas Unix por meio do comando `ln`. Um hard link é criado com `ln datei1 linkdateiname1`, enquanto um soft link é gerado com `ln -s datei1 linkdateiname1`.

O uso de links oferece várias vantagens:

- Uso eficiente de armazenamento, já que várias referências para os mesmos dados são possíveis.
- Flexibilidade na organização de arquivos e diretórios.
- Possibilidade de tornar arquivos disponíveis em vários locais do sistema de arquivos sem duplicá-los.

:::quiz{src="05-06-geteilte-dateien.quiz.json"}:::