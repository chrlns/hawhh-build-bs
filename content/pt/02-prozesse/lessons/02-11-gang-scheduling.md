---
title: Escalonamento Gang (Gang-Scheduling)
chapter: 02-prozesse
lesson: 02-11-gang-scheduling
order: 11
machine_translated: true
---
### Escalonamento Gang (Gang-Scheduling)

O escalonamento Gang é uma técnica desenvolvida especialmente para otimizar threads que se comunicam frequentemente entre si. Nesse procedimento, threads pertencentes juntas são consideradas como um grupo («gang») e escalonadas em conjunto.

O principal objetivo do escalonamento Gang é permitir que todos os membros de um grupo executem simultaneamente em CPUs diferentes, desde que haja CPUs suficientes disponíveis. Isso significa que todas as threads em todas as CPUs envolvidas começam e terminam suas fatias de tempo de forma sincronizada.

A grande vantagem dessa abordagem está na redução dos tempos de espera na comunicação entre threads. Como todas as threads de um grupo estão ativas simultaneamente, elas não precisam esperar que outras threads de seu grupo recebam tempo de CPU. Isso pode aumentar consideravelmente a eficiência de aplicações que dependem fortemente da comunicação entre threads.

O escalonamento Gang pode ser especialmente útil em ambientes com processamento paralelo intensivo, como cálculos científicos ou operações específicas de banco de dados. Do ponto de vista da eficiência do cache, esse procedimento pode ser subótimo se os processos não possuírem um cache comum (grande) e os dados compartilhados das threads precisarem ser mantidos sincronizados em caches de processadores diferentes.

:::quiz{src="02-11-gang-scheduling.quiz.json"}:::