---
title: Exercícios e tarefas
chapter: 03-synchronisation
lesson: 03-19-uebungen
order: 19
machine_translated: true
---
Exercícios e tarefas sobre o tema sincronização:

1. O que se entende por uma seção crítica?
2. Cite os seis critérios que as soluções para exclusão mútua devem atender.
3. Explique a diferença entre um semáforo e um mutex.
4. Quais são as operações básicas de um semáforo?

5. Explique o conceito de spinlock e discuta suas vantagens e desvantagens.
6. Descreva o funcionamento da instrução TestAndSet e sua importância para a sincronização.
7. Como funciona um monitor e que vantagens ele oferece em comparação com semáforos?
8. Explique a diferença entre envio bloqueante e envio não bloqueante no message passing.
9. Qual é a diferença entre endereçamento direto e indireto no message passing?

10. Implemente uma solução para o problema do produtor-consumidor com semáforos em pseudocódigo.
11. Explique o funcionamento das barreiras e implemente uma barreira com mutex em pseudocódigo.
12. Compare os mecanismos de sincronização em UNIX e Windows. Quais semelhanças e diferenças existem?
13. Explique as quatro condições necessárias para um deadlock e dê um exemplo para cada condição.
14. Descreva o algoritmo do banqueiro para a evitação de deadlocks e discuta sua aplicabilidade prática.

15. Projete uma solução para o problema do jantar dos filósofos usando monitores em Java. Explique como sua solução impede deadlocks.
16. Implemente sua própria classe de semáforo em Java usando primitivos de sincronização de nível mais baixo (por exemplo, `wait()` e `notify()`).
17. Compare as várias estratégias de tratamento de deadlocks (impedimento, evitação, detecção e recuperação) quanto às suas vantagens e desvantagens em sistemas reais.
18. Projete um protocolo para sincronização distribuída em uma rede de computadores que evite deadlocks e lida de forma eficiente com a latência de rede e falhas.
19. Analise os efeitos de vários mecanismos de sincronização no desempenho e na escalabilidade de sistemas multicore. Proponha otimizações para cenários de sincronização frequentes.

:::quiz{src="03-19-uebungen.quiz.json"}:::