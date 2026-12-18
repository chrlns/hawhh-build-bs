---
title: Exercícios e tarefas
chapter: 02-prozesse
lesson: 02-15-uebungen
order: 15
machine_translated: true
---
Tarefas sobre o tema processos:

1. Qual é a diferença entre um programa e um processo?
2. Cite os três estados principais de um processo.
3. O que é um bloco de controle de processo (PCB) e quais informações ele contém?
4. Explique a diferença entre uma thread e um processo.
5. O que se entende por «pseudo-paralelismo» em processos?
6. Descreva o layout típico de um processo na memória principal.
7. Explique o funcionamento da chamada de sistema `fork()` no Unix/Linux.
8. Qual é o objetivo da chamada de sistema `exec()` e por que apenas `fork()` não basta para a criação de processos?
9. Que vantagens as threads oferecem em relação aos processos?
10. Explique a diferença entre kernel-level threads e user-level threads.
11. Compare a criação de processos no Unix/Linux com a do Windows.
12. Explique o conceito de multilevel feedback queueing no escalonamento (scheduling).
13. Descreva o funcionamento do algoritmo de escalonamento Round-Robin e discuta suas vantagens e desvantagens.
14. Como funciona o escalonamento baseado em prioridade no Windows? Explique as diferentes classes de prioridade.
15. Explique o conceito de escalonamento Gang (gang scheduling) em sistemas multiprocessadores.
16. Implemente em Java um programa que crie várias threads e coordene sua execução. Utilize os métodos `sleep()`, `interrupt()` e `join()`.
17. Explique o funcionamento do Completely Fair Scheduler (CFS) no Linux. Como a justiça (fairness) entre os processos é garantida nesse processo?
18. Compare os diferentes algoritmos de escalonamento (FCFS, SJF, SRTF, Round-Robin, baseado em prioridade) quanto à sua adequação para diferentes cenários de aplicação (processamento em lote, sistemas interativos, sistemas de tempo real).
19. Projete um método de escalonamento para um sistema multiprocessador que garanta tanto uma boa distribuição de carga quanto um uso eficiente do conteúdo do cache.
20. Analise os efeitos de diferentes tamanhos de fatia de tempo no escalonamento Round-Robin sobre o desempenho do sistema. Considere o compromisso (trade-off) entre tempo de resposta e overhead por trocas de contexto.

:::quiz{src="02-15-uebungen.quiz.json"}:::