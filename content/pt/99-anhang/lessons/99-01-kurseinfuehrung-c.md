---
title: Breve introdução ao C
chapter: 99-anhang
lesson: 99-01-kurseinfuehrung-c
order: 1
machine_translated: true
---
## Visão geral

Apesar do esforço para tornar a linguagem de programação Rust adequada para a programação de sistemas, a mais antiga linguagem C continua sendo a linguagem de programação mais importante para a programação de sistemas. C possui relativamente poucas palavras-chave e um escopo de linguagem reduzido, mas é justamente por isso que talvez seja muito poderosa e versátil. A elegância sintática de linguagens mais modernas, porém, lhe falta.

Um programa em C consiste em pelo menos um arquivo .c mais eventuais arquivos de cabeçalho (headers), que são incorporados por meio de diretivas de inclusão (include). A biblioteca padrão disponibiliza declarações de funções e constantes nos correspondentes arquivos de cabeçalho.

Com

```c
#include <stdio.h>
```

pode-se, por exemplo, incorporar o arquivo de cabeçalho para funções da entrada/saída (I/O) padrão. As diretivas de inclusão ficam no início do arquivo .c.

Em seguida seguem, se for o caso, declarações e definições de variáveis globais ou externas; no entanto, segue-se pelo menos a definição de uma função main, que serve como ponto de entrada no programa.

Um programa HelloWorld:

```c
#include <stdio.h>

int main() {
    printf("Hello World\n");
    return 0;
}
```

## Tipos de dados

C conhece tipos de dados para números inteiros e números de ponto flutuante, bem como para caracteres e, com uma extensão (C99) ou desde o C23 também, valores booleanos.

### Números inteiros

Em termos básicos, C conhece o tipo inteiro (abreviadamente `int`) para números inteiros.

Qual o tamanho de um `int` depende do compilador utilizado ou da arquitetura do processador. No mínimo, o `int` abrange 16 bits, na maioria das vezes 32 bits ou às vezes até 64 bits. O comprimento real está registrado na constante `INT_MAX` (definida em `limits.h`).

### Números de ponto flutuante

C conhece números de ponto flutuante com precisão simples (`float` com 32 bits) e dupla precisão (`double` com 64 bits) segundo o padrão IEEE-754.

No código, podem ser usados os literais para ambos os tipos:

```c
float f = 3.14f;   // Einfache Genauigkeit
double d = 3.1415; // Doppelte Genauigkeit
```

### Caracteres e cadeias de caracteres

Como tipo de caractere usa-se o `char`, que geralmente tem 8 bits de tamanho, às vezes também 16 bits. Os literais char são colocados entre apóstrofos simples.

Exemplo:

```c
	char c = 'A';
```

Infelizmente, C não conhece um tipo de dados próprio para strings de caracteres; por isso, é preciso usar um array de char, no qual pode ser usado pelo menos um string como literal.

Exemplo:

```c
const char* str = "Hallo Welt";
```

### Valores booleanos

Durante muito tempo, C não teve um tipo booleano; resolvia-se o problema atribuindo a um valor numérico 0 (false) ou 1 (true). Isso podia ser usado inclusive em ramificações:

Exemplo:

```c
	int wahr = 1;
	if (wahr) { 
	//..
	}
```

Isso é, contudo, propenso a erros, de modo que com o padrão C99 foi disponibilizado um arquivo de cabeçalho
`stdbool.h`, que introduz um tipo de dados `bool` com os dois possíveis valores `true` ou `false`.

Desde o padrão C23 esse arquivo de cabeçalho não é mais necessário, pois o tipo `bool` agora está integrado de forma fixa na linguagem.

### Arrays

*[em andamento]*

### Tipos definidos pelo usuário

*[em andamento]*

## Instruções

*[em andamento]*

### Ramificação

*[em andamento]*

### Repetição

*[em andamento]*

## Funções

*[em andamento]*