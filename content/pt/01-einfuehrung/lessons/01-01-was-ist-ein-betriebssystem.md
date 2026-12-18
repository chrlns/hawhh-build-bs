---
title: O que é um sistema operacional?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
machine_translated: true
---
## Visão geral

Os sistemas operacionais formam a base dos sistemas de computador modernos e desempenham, por isso, um papel central na tecnologia da informação. Eles funcionam como intermediários frequentemente invisíveis, como interface entre o hardware de um computador e os programas de aplicação executados sobre ele. Neste capítulo introdutório, exploraremos os conceitos, funções e estruturas fundamentais dos sistemas operacionais, em particular dos kernels (núcleos) de sistemas operacionais.

Começamos com a reflexão sobre a questão *O que é um sistema operacional?*, a fim de desenvolver uma compreensão das tarefas e da importância deste software complexo. Em seguida, lançamos um olhar sobre a absolutamente fascinante história dos sistemas operacionais, que está estreitamente ligada ao desenvolvimento da tecnologia de computadores.

Também conheceremos diferentes estruturas (ou arquiteturas) de kernels de sistemas operacionais, de sistemas monolíticos até microkernels.

Por fim, neste capítulo dedicaremos atenção aos fundamentos do Linux, um dos kernels de sistemas operacionais mais importantes e difundidos da atualidade. Isso não apenas aprofundará nossa compreensão da aplicação prática dos conceitos de sistemas operacionais, mas também criará uma base para as tarefas de prática laboratorial.

Ao longo deste documento, lidaremos com os conceitos fundamentais que estão na base de todos os sistemas operacionais modernos. Isso inclui temas como gestão de processos, gerenciamento de memória, sistemas de arquivos, aspectos de segurança e virtualização.

:::info{title="Notas sobre a implementação de sistemas operacionais"}
Este documento não é um guia de implementação de um novo sistema operacional. Ainda assim, é certamente interessante dar uma olhada por baixo do capô dos sistemas operacionais. Faremos isso ao longo do documento, dentro do escopo literal destes quadros de texto, quando for adequado ao tema.
:::

:::try{title="Notas sobre a aplicação prática"}
Ao longo do documento, há aqui e ali coisas práticas que podem ser experimentadas diretamente. Eu as apresento nestes quadros de texto.

Quando comandos de shell são indicados, preste atenção no primeiro caractere:
`# Dies ist ein Befehl, der root-Rechte erfordert` e
`$ dies ist ein Befehl, der nur normale Benutzerrechte erfordert`.
:::

Presumivelmente, toda pessoa que já utilizou um dispositivo técnico não trivial já teve contato com um sistema operacional e talvez tenha até certa ideia do que ele é. Motivo mais que suficiente para olharmos mais de perto uma definição e as áreas de tarefas dos sistemas operacionais.

### Definição e tarefas

Um sistema operacional é um software complexo que funciona como interface entre o hardware de um computador e os programas de aplicação (Tanenbaum/Woodhull 2006, p. 4 e ss.; Tanenbaum 1995, p. 5 e ss.). A complexidade não é uma condição necessária para um sistema operacional, mas resulta das tarefas centrais que ele deve cumprir:

- Inicialização e gerenciamento ou organização dos recursos de hardware
- Fornecimento de uma interface uniforme para programas de aplicação
- Coordenação de processos (aplicações) em execução simultânea
- Garantia da segurança do sistema e da proteção de dados

O sistema operacional forma assim a camada básica de software que permite o funcionamento de um computador e controla a execução de aplicações e tarefas.

:::quiz{src="01-01-was-ist-ein-betriebssystem.quiz.json"}:::