---
title: fsck - Funcionamento e algoritmos
chapter: 05-dateisysteme
lesson: 05-10-fsck-funktionsweise-und-algorithmen
order: 10
machine_translated: true
---
### fsck - Funcionamento e algoritmos

A ferramenta Unix «fsck» (File System Consistency Check) é um exemplo especialmente refinado de ferramenta de verificação de consistência. Seu funcionamento pode ser dividido em várias fases:

1. Verificação do superblock: primeiramente, o superblock é verificado quanto à validade e à consistência. Em caso de erros graves, o fsck pode recorrer a uma cópia de backup do superblock.

2. Blocos livres e i-nodes: o fsck cria duas tabelas separadas - uma para blocos usados com base nas informações do i-node e uma para blocos livres com base na lista de blocos livres atual. Cada bloco deve aparecer exatamente uma vez em uma das duas tabelas.

3. Estrutura de diretórios: a hierarquia de diretórios é percorrida para garantir que todas as entradas de diretório sejam válidas e apontem para i-nodes existentes.

4. Contador de links: o número de hard links de cada arquivo é verificado e comparado com o valor armazenado no i-node.

5. Blocos de dados: garante-se que todos os blocos de dados atribuídos a arquivos estejam marcados como ocupados e não apareçam na lista de blocos livres.

Na execução dessas verificações, várias inconsistências podem ocorrer:

- Blocos ausentes: se um bloco não estiver marcado nem como ocupado nem como livre, o fsck o adiciona à lista de blocos livres ou cria um novo arquivo no diretório «Lost+Found».
- Blocos duplicados na lista de blocos livres: o fsck limpa a lista de blocos livres removendo os duplicados.
- Blocos atribuídos a vários arquivos: nesse caso, o fsck copia o conteúdo para um novo bloco livre e ajusta um dos i-nodes afetados de acordo.

É importante observar que o fsck e ferramentas semelhantes, embora possam corrigir muitas inconsistências, não oferecem garantia de recuperação completa de todos os dados. Em alguns casos, os dados podem ser perdidos de forma irreparável, especialmente se estruturas críticas do sistema de arquivos foram danificadas.

Sistemas de arquivos como ext4 ou ZFS implementam técnicas adicionais, como journaling ou copy-on-write, para reduzir a probabilidade de inconsistências e acelerar a recuperação. Sistemas de arquivos com journaling registram as alterações antes de elas serem de fato executadas, o que permite uma recuperação mais rápida após uma falha do sistema.

:::quiz{src="05-10-fsck-funktionsweise-und-algorithmen.quiz.json"}:::