---
title: Operações de arquivo e operações de diretório
chapter: 05-dateisysteme
lesson: 05-02-dateioperationen-und-verzeichnisoperationen
order: 2
machine_translated: true
---
### Operações de arquivo e operações de diretório

Os sistemas operacionais disponibilizam uma série de operações para interagir com arquivos e diretórios.

Entre as operações básicas de arquivo estão criar (`create`), excluir (`remove`), abrir (`open`), fechar (`close`), ler (`read`), escrever (`write`), anexar (`append`) e definir a posição de leitura/gravação (`seek`). Além disso, atributos podem ser lidos e definidos, arquivos podem ser renomeados e referências simbólicas ou diretas (links) podem ser criadas. Essas operações estão tipicamente disponíveis como chamadas de sistema.

Sistemas compatíveis com POSIX oferecem funções padronizadas como `open()`, `close()`, `read()`, `write()` e `fcntl()`. Essas funções trabalham tipicamente de forma síncrona (bloqueante), mas em implementações avançadas também podem ser executadas de forma assíncrona.

Uma forma especial de acesso a arquivos são os arquivos mapeados em memória (memory mapped files), nos quais os arquivos são mapeados diretamente na memória virtual, o que permite um acesso paralelo e aleatório de vários processos. Além disso, dessa forma é possível abrir e editar arquivos muito grandes que, de outro modo, não caberiam na memória principal.

As operações de diretório incluem criar (`mkdir`), excluir (`rmdir`), abrir (`opendir`), fechar (`closedir`) e ler (`readdir`) diretórios. Essas operações especiais complementam as operações gerais de arquivo, uma vez que os diretórios, em última análise, também podem ser considerados como arquivos especiais.

:::quiz{src="05-02-dateioperationen-und-verzeichnisoperationen.quiz.json"}:::