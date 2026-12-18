---
title: Gerenciamento de recursos
chapter: 01-einfuehrung
lesson: 01-03-ressourcenverwaltung
order: 3
machine_translated: true
---
### Gerenciamento de recursos

Outro aspecto central de um sistema operacional é o gerenciamento eficiente dos recursos de hardware disponíveis (recursos de operação) (Tanenbaum 1995, p. 7). Isso abrange:

- Planejamento do tempo de CPU (escalonamento / scheduling)
- Gerenciamento de memória (memória principal e memória de armazenamento)
- Gerenciamento de dispositivos de entrada e saída (em geral: hardware)
- Coordenação de processos e threads concorrentes

O sistema operacional deve garantir que os recursos limitados do sistema de computador sejam utilizados de forma eficiente. Ele decide qual programa pode acessar quais recursos quando, e assegura uma distribuição justa dos recursos entre os programas em execução.

Um exemplo ilustrativo do gerenciamento de recursos é a execução de vários programas simultaneamente. O sistema operacional precisa decidir como o tempo de CPU é dividido entre os programas, como a memória principal disponível é alocada e como conflitos em acessos simultâneos a componentes de hardware são resolvidos.

Por meio desse abrangente gerenciamento de recursos, o sistema operacional possibilita a operação eficiente e paralela de vários programas em um único sistema de computador, o que forma a base para os sistemas de multitarefa modernos (Silberschatz et al. 2018). O desenvolvimento posterior dos sistemas operacionais ocorreu, portanto, a partir da simples necessidade, porque de outra forma o hardware cada vez mais complexo não poderia ser usado de forma útil. Uma razão para dar uma olhada rápida na história dos sistemas operacionais.

:::quiz{src="01-03-ressourcenverwaltung.quiz.json"}:::