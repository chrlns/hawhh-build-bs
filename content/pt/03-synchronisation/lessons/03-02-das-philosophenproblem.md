---
title: O problema do jantar dos filósofos
chapter: 03-synchronisation
lesson: 03-02-das-philosophenproblem
order: 2
machine_translated: true
---
### O problema do jantar dos filósofos

O problema do jantar dos filósofos (dining philosophers problem), formulado pela primeira vez por Edsger Dijkstra, é um exemplo clássico de problemas de sincronização na computação. Ele ilustra os desafios da atribuição de recursos e da evitação de deadlocks.

O problema descreve uma situação em que $n$ filósofos estão sentados em torno de uma mesa redonda. Cada filósofo tem um prato de espaguete à sua frente e um garfo entre si e seu vizinho. Para poder comer, um filósofo precisa de dois garfos. Os filósofos alternam entre pensar e comer, devendo, para comer, pegar ambos os garfos vizinhos.

O desafio consiste em desenvolver um algoritmo que permita a todos os filósofos comer alternadamente, sem que surjam problemas (por exemplo, se todos pegarem simultaneamente o garfo direito e esperarem pelo esquerdo) e sem que filósofos individuais passem fome (ou seja, nunca tenham a oportunidade de comer).

*[em andamento]*

### Requisitos para soluções de exclusão mútua

Soluções eficazes para a exclusão mútua devem atender aos seguintes critérios:

1. *Exclusão mútua*: em nenhum instante de tempo pode haver mais de um processo na seção crítica.
2. *Progresso*: processos fora da seção crítica não podem impedir outros processos de entrar na seção crítica.
3. *Espera limitada*: nenhum processo pode ter de esperar indefinidamente para entrar na seção crítica.
4. *Desempenho*: a solução não deve prejudicar excessivamente o desempenho do sistema.
5. *Justiça (fairness)*: todos os processos devem ter as mesmas chances de entrar na seção crítica.
6. *Escalabilidade*: a solução deve funcionar de forma eficiente mesmo com um grande número de processos.