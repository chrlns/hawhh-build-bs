---
title: Estruturas de sistemas operacionais
chapter: 01-einfuehrung
lesson: 01-09-strukturen
order: 9
machine_translated: true
---
A estrutura de um sistema operacional determina de forma decisiva seu desempenho, flexibilidade, segurança e manutenibilidade. Ao longo do desenvolvimento dos sistemas operacionais, diferentes abordagens surgiram, cada uma com vantagens e desvantagens específicas. Nesta seção, examinaremos as estruturas de sistemas operacionais mais importantes e compararemos suas características.

### Sistemas monolíticos

Os sistemas monolíticos representam a abordagem tradicional da arquitetura de sistemas operacionais. Nesta estrutura, todo o sistema operacional roda como «um programa» no modo kernel. Todas as funções do sistema operacional estão estreitamente entrelaçadas entre si e compartilham um espaço de endereçamento comum. Isso leva a uma comunicação muito eficiente entre as diferentes partes do sistema, já que chamadas de funções podem ocorrer diretamente e sem sobrecarga (overhead). Tecnicamente, todas as partes do kernel são linkadas em um único programa.

Versões iniciais do Unix e do kernel Linux (embora o kernel Linux moderno possa ser considerado um kernel híbrido) são exemplos de sistemas monolíticos. A principal vantagem desta estrutura reside em seu desempenho, já que o acesso direto aos recursos de hardware e a estreita integração de todos os componentes permitem uma execução rápida.

No entanto, esta estrutura também traz desvantagens consideráveis. A complexidade e as diversas dependências entre as funções tornam os sistemas monolíticos difíceis de manter e de expandir. Um erro em uma parte do sistema pode potencialmente derrubar todo o sistema, o que compromete a estabilidade e a confiabilidade.

:::quiz{src="01-09-strukturen.quiz.json"}:::