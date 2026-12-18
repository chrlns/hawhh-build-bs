---
title: Gerenciamento e escalonamento (scheduling) de threads
chapter: 02-prozesse
lesson: 02-06-threadverwaltung-und-scheduling
order: 6
machine_translated: true
---
### Gerenciamento e escalonamento (scheduling) de threads

O gerenciamento e o escalonamento (scheduling) de threads podem ocorrer em dois níveis fundamentais: no nível do sistema operacional (kernel-level threads) ou no nível da aplicação (user-level threads). Nas kernel-level threads, o sistema operacional assume o gerenciamento completo. Este é o caso normal para sistemas operacionais modernos. Isso permite que o sistema operacional planeje e gerencie as threads diretamente, o que é útil quando uma thread é bloqueada, pois outra thread do mesmo processo pode usar a CPU imediatamente.

As user-level threads, por outro lado, são gerenciadas pelo próprio processo de aplicação, sem que o kernel tenha conhecimento disso. Isso pode ser útil em sistemas que não oferecem suporte nativo a threads, mas tem a desvantagem de que uma thread bloqueante pode bloquear todo o processo.

O escalonamento (scheduling) de threads segue princípios semelhantes aos do escalonamento de processos, com algoritmos como Round-Robin ou escalonamento baseado em prioridade. Em sistemas multiprocessadores, são empregadas técnicas especiais como o escalonamento *Gang* (gang scheduling), em que threads pertencentes juntas são executadas como um grupo em CPUs diferentes simultaneamente. Isso impede que processos com muitas threads recebam mais recursos do que processos com apenas uma thread.

### Problemas no multithreading

*[em andamento]*

### Threads em Java

A linguagem de programação Java oferece um suporte integrado a threads. Os principais conceitos da programação com threads em Java incluem:

- A classe `Thread` e a interface `Runnable`
- Métodos para criação, controle e sincronização de threads
- A palavra-chave `synchronized` para segurança de threads

Existem outros conceitos de multithreading (por exemplo, thread pools) e mecanismos de sincronização em Java, que deixamos de fora neste ponto.

Uma thread Java pode ser criada pela extensão da classe `Thread` ou pela implementação da interface `Runnable`. O método `run()` define o código que é executado na thread. As threads são iniciadas com o método `start()`, que internamente chama o método `run()`. Tipicamente, threads Java são mapeadas sobre threads de sistema operacional, mas isso não é obrigatório. É possível (e as JVMs para sistemas embarcados também o fazem) implementar threads Java como user-level threads («green» threads).

### POSIX threads

As POSIX threads, frequentemente denominadas `pthreads`, são uma interface de programação C padronizada para a criação e o gerenciamento de threads em C/C++ e nas linguagens de programação com ela compatíveis. Elas oferecem uma API multiplataforma para programação com threads em sistemas operacionais semelhantes a Unix. Funções importantes da API pthreads incluem:

- `pthread_create()` para criar novas threads
- `pthread_join()` para aguardar o encerramento de uma thread
- `pthread_mutex_lock()` e `pthread_mutex_unlock()` para a sincronização de threads