---
title: Escalonamento (scheduling) e otimização de I/O
chapter: 06-eingabeausgabe
lesson: 06-07-io-scheduling
order: 7
machine_translated: true
---
O gerenciamento eficiente de operações de entrada e saída é mais um aspecto dos sistemas operacionais. O escalonamento (scheduling) e a otimização de I/O visam melhorar o desempenho do sistema como um todo, minimizando a latência, maximizando a vazão (throughput) e otimizando o uso dos recursos.

### Fundamentos do escalonamento de I/O

O escalonamento de I/O refere-se à ordem em que as requisições de entrada e saída são processadas. Um escalonador de I/O eficaz deve levar em conta diferentes objetivos, frequentemente concorrentes:

- Minimização do tempo de busca (nos discos rígidos mecânicos)
- Priorização de requisições críticas em relação ao tempo
- Fairness entre diferentes processos
- Maximização da vazão geral
- Cumprimento de condições de tempo (timing)

### Algoritmos de escalonamento de I/O

Existem vários algoritmos para o escalonamento de I/O, que são usados conforme o caso de aplicação e as características do hardware. Abordagens clássicas são:

#### First-Come, First-Served (FCFS)

A abordagem mais simples processa as requisições na ordem de sua chegada. Embora justo, o FCFS pode levar a um desempenho subótimo, especialmente em discos rígidos mecânicos, pois não considera a localidade espacial.

#### Shortest Seek Time First (SSTF)

Este algoritmo escolhe a requisição que exige o menor tempo de busca a partir da posição atual do cabeçote de leitura. O SSTF pode aumentar a vazão, mas traz o risco de inanição (starvation) de requisições para setores distantes.

#### SCAN (Elevator Algorithm)

O algoritmo SCAN move o cabeçote de leitura em uma direção ao longo do disco e atende todas as requisições nesse caminho, antes de inverter a direção. Isso reduz o tempo de espera médio e previne a inanição.

#### C-SCAN (Circular SCAN)

Uma variação do SCAN, em que o cabeçote de leitura, ao atingir a faixa externa, retorna diretamente ao início, sem atender requisições no caminho de volta. Isso resulta em um tempo de espera mais uniforme para todas as faixas.

### Técnicas de otimização

Além do escalonamento, existem outras técnicas para otimizar o desempenho de I/O:

#### Caching e buffering

Ao manter em cache na memória principal dados acessados com frequência, podem-se evitar acessos repetidos a mídias de armazenamento mais lentas. O kernel Linux, por exemplo, usa um cache para manter no conteúdo de arquivos e metadados na RAM.

#### Read-Ahead e Write-Back

Técnicas de read-ahead antecipa acessos de leitura futuros e carrega dados proativamente no cache. O write-back adia a escrita no disco rígido para agrupar várias operações de escrita e reduzir o número de operações físicas de I/O.

#### I/O-Merging e sorting

Requisições de I/O vizinhas ou sobrepostas podem ser combinadas para reduzir o número de acessos físicos. O sorting ordena as requisições conforme sua posição física na mídia de armazenamento, para minimizar o tempo de busca.

### Escalonadores de I/O do Linux

O kernel Linux oferece vários escalonadores de I/O, que podem ser escolhidos conforme a carga de trabalho e as características do hardware:

- CFQ (Completely Fair Queuing): Divide a largura de banda de I/O disponível de forma justa entre todos os processos.
- Deadline: Garante uma latência máxima para requisições de leitura e escrita.
- NOOP: Um escalonador FIFO simples, usado principalmente para unidades de estado sólido (SSDs).

A escolha do escalonador ótimo depende de fatores como o tipo da mídia de armazenamento, a característica da carga de trabalho e os requisitos das aplicações.

:::quiz{src="06-07-io-scheduling.quiz.json"}:::