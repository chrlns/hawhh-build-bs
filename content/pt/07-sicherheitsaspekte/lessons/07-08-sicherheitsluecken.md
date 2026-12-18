---
title: Exploração de falhas de segurança
chapter: 07-sicherheitsaspekte
lesson: 07-08-sicherheitsluecken
order: 8
machine_translated: true
---
A exploração de falhas de segurança em sistemas operacionais e aplicações constitui uma séria ameaça à integridade e à segurança dos sistemas computacionais. Nesta seção são discutidas diferentes técnicas para explorar vulnerabilidades, bem como contramedidas implementadas em sistemas operacionais modernos.

### Ataques de buffer overflow

Os ataques de buffer overflow estão entre as técnicas clássicas para explorar falhas de segurança em sistemas de software. Neste tipo de ataque, mais dados são escritos em um buffer do que ele é capaz de conter, com o que áreas de memória adjacentes são sobrescritas. Isso pode levar a que o atacante manipule o fluxo de controle do programa e execute código próprio.

Um exemplo típico de buffer overflow é o uso de funções inseguras como `strcpy` em C, que não realizam nenhuma verificação do tamanho do buffer antes da escrita. Por meio da sobrescrita direcionada do ponteiro de retorno na pilha, um atacante pode desviar a execução do programa para um endereço arbitrário, tipicamente para código malicioso introduzido de forma dissimulada.

### Proteção de execução de dados e Return-to-libc

Em resposta aos ataques de buffer overflow, foi introduzida a proteção de execução de dados (Data Execution Prevention, DEP). As CPUs modernas suportam isso por meio do bit NX (No-eXecute), que impede que dados em segmentos que não são de código possam ser executados. Isso dificulta para os atacantes executar diretamente código introduzido de forma dissimulada.

Como resposta a essa medida de proteção, os atacantes desenvolveram a técnica «Return-to-libc». Em vez de introduzir código próprio de forma dissimulada, o retorno é manipulado de modo a apontar para uma função de biblioteca já presente na memória. Um alvo comum é a função `system()` na biblioteca padrão de C, que permite executar comandos arbitrários do shell.

### Ataques de code-reuse

Os ataques de code-reuse, como o Return-Oriented Programming (ROP), representam um desenvolvimento da abordagem Return-to-libc. Nesta técnica, o atacante procura no código de programa já existente por curtas sequências de código (os chamados *gadgets*) que terminam com uma instrução de retorno. Por meio do encadeamento hábil desses gadgets, pode-se gerar um comportamento complexo sem introduzir código próprio de forma dissimulada.

Este tipo de ataque é especialmente eficaz contra sistemas com proteção de execução de dados ativada, pois utiliza apenas código executável já existente.

### Endereçamento Aleatório do Layout (Address Space Layout Randomization, ASLR)

Para dificultar os ataques de code-reuse, foi introduzida a Endereçamento Aleatório do Layout (Address Space Layout Randomization, ASLR). A ASLR randomiza os endereços de memória de segmentos de programa e bibliotecas a cada inicialização do programa. Isso dificulta para os atacantes prever com precisão os endereços de funções ou gadgets.

Embora a ASLR melhore consideravelmente a segurança, ela não é intransponível. Os atacantes desenvolveram técnicas para contornar a ASLR, por exemplo, explorando vazamentos de memória ou por meio de ataques repetidos que apostam em probabilidades estatísticas.

### Ataques sem alteração do fluxo de controle

Nem todos os ataques visam alterar o fluxo de controle de um programa. Alguns ataques manipulam em vez disso valores de dados para influenciar o comportamento do programa ou extrair informações sensíveis. Este tipo de ataques, frequentemente denominados «Data-Only Attacks», é especialmente difícil de detectar e impedir, pois não causa anomalias óbvias no fluxo do programa.

:::quiz{src="07-08-sicherheitsluecken.quiz.json"}:::