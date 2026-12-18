---
title: Escalonamento multiprocessador
chapter: 02-prozesse
lesson: 02-10-multiprozessor-scheduling
order: 10
machine_translated: true
---
Os algoritmos de escalonamento (scheduling) examinados até pressupunham que a CPU é um único recurso, que está ou ocupado ou não ocupado. Isso, no entanto, geralmente não corresponde à realidade, pois hoje até mesmo microcontroladores são equipados com vários núcleos de CPU. No caso mais simples, trata-se de dois ou mais núcleos de CPU do mesmo tipo, ou seja, o recurso CPU é multiplicado. O escalonador (scheduler) deve agora distribuir os processos prontos para execução por vários núcleos de tal forma que estes estejam igualmente ocupados. Se necessário, processos em execução também precisam ser movidos para outro núcleo. nisso, o escalonador também deve levar em conta a eficiência dos caches do processador, que podem se tornar inválidos ao mover para outro núcleo. Adicionalmente, o consumo de energia (importante especialmente para dispositivos móveis) e o calor gerado devem ser considerados, pois este último é cada vez mais frequentemente o fator limitante de desempenho em sistemas de computador.

CPUs mais complexas para sistemas desktop ou dispositivos móveis possuem vários tipos de núcleos de CPU, por exemplo, núcleos mais fracos, que consomem pouca energia, e núcleos fortes para requisitos de desempenho máximos. Portanto, é realmente um desafio conciliar os diferentes requisitos em núcleos de CPU heterogêneos.

### Multiprocessamento simétrico (SMP)

*[em andamento]*

### Time-sharing com filas de prioridade compartilhadas

Nessa abordagem, o sistema utiliza uma única fila de prontos (Ready-Queue) compartilhada com filas de prioridade para todas as CPUs disponíveis. Assim que uma CPU fica livre, a ela é atribuído o processo (ou thread) com a prioridade mais alta da fila compartilhada.

Esse procedimento oferece a vantagem de uma implementação simples e de uma boa distribuição de carga, pois todas as CPUs podem acessar com direitos iguais o pool completo de processos disponíveis. Pode, porém, levar a problemas quando processos trocam frequentemente entre CPUs diferentes, o que pode prejudicar a eficiência do cache. Também em sistemas com núcleos de CPU heterogêneos, uma fila compartilhada é desfavorável.

### Time-sharing com filas de prioridade próprias

Em contraste com a abordagem anterior, neste procedimento cada CPU possui suas próprias filas de prioridade. Na criação, um processo (ou thread) é primeiramente atribuído a uma CPU específica, tipicamente àquela com a fila mais curta.

Uma vantagem essencial dessa abordagem é a melhor afinidade de cache (cache affinity), pois os processos são em regra executados na mesma CPU e, portanto, podem aproveitar dados já presentes no cache. Para garantir uma ocupação uniforme, é permitido a uma CPU «roubar» processos de outras CPUs (work stealing), caso suas próprias filas estejam completamente vazias.