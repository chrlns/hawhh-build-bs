---
title: Comunidade de desenvolvimento do kernel Linux
chapter: 01-einfuehrung
lesson: 01-14-linux-kernel-development-community
order: 14
machine_translated: true
---
### Comunidade de desenvolvimento do kernel Linux

Um dos aspectos mais notáveis do Linux na época de seu surgimento é sua comunidade de desenvolvimento. O processo aberto de desenvolvimento do kernel Linux é um exemplo exemplar de desenvolvimento open-source bem-sucedido e de cooperação distribuída e, no geral, incentivou a comunidade open-source. O sistema de controle de versões Git também surgiu inicialmente para o desenvolvimento do kernel Linux (Linus Torvalds teve os seus dedos em jogo também aqui).

As fontes atuais do Linux estão disponíveis em [https://www.kernel.org](https://www.kernel.org) e a comunicação da comunidade acontece principalmente pela Linux Kernel Mailing List (lkml). A base de código está dividida em subsistemas, sendo que cada subsistema tem seu próprio mantenedor. Esta estrutura é organizada hierarquicamente, com Linus Torvalds no topo como instância final de decisão para alterações no kernel.

Essa combinação de capacidade técnica e desenvolvimento comunitário torna o Linux em um objeto de estudo interessante para todos os que se ocupam de sistemas operacionais. Ele encarna muitos dos princípios e conceitos que discutiremos aqui e, ao mesmo tempo, oferece visões práticas sobre os desafios e as soluções do desenvolvimento moderno de sistemas operacionais. Para nós, razão mais que suficiente para recorrer várias vezes ao Linux como exemplo prático ao longo do documento.

:::info{title="Qual linguagem de programação?"}
A pergunta sobre em qual linguagem de programação os kernels de sistemas operacionais são criados pode ser respondida bem rapidamente: Quase sempre C, com um pouco de assembly.

Existem sistemas operacionais experimentais que, por exemplo, tentam integrar Java no kernel, mas a adequação prática aqui é questionável. Mais interessantes são abordagens que usam a linguagem de programação relativamente nova Rust, que é bastante compatível com módulos em C. Linus Torvalds anunciou que aceitará código Rust no kernel Linux.

É de se supor que Rust, no longo prazo, substituirá a linguagem C como linguagem principal para o desenvolvimento de sistemas.
:::

:::quiz{src="01-14-linux-kernel-development-community.quiz.json"}:::