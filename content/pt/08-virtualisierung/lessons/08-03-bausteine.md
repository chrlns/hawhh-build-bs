---
title: Componentes técnicos da virtualização
chapter: 08-virtualisierung
lesson: 08-03-bausteine
order: 3
machine_translated: true
---
### CPU virtual

Uma CPU virtual (VCPU) representa um estado de CPU para uma VM. O VMM alterna, na troca de contexto (context switch), do processo da VM para um estado de VCPU. Uma VCPU por VM significa que um processo de VM é executado no host por VM.

### Trap-and-Emulate

Trap-and-Emulate é um mecanismo que permite que uma VM execute código de modo kernel para o seu sistema operacional convidado. O processo da VM é executado tipicamente no modo usuário (user-mode) do host. Quando a VM executa código privilegiado que exige o modo kernel físico, isso provoca no host um erro que é interceptado por meio de um trap no VMM. O VMM então emula a instrução privilegiada e atualiza a VCPU.

### Binary Translation

Binary Translation é um método em que o VMM substitui instruções privilegiadas do sistema convidado por instruções não privilegiadas que modificam o estado da VCPU conforme desejado. Para isso, o VMM precisa se interpor na execução da VCPU. Cacheamento pode melhorar o desempenho nesse ponto.

### Nested Page Tables (NPTs)

Nested Page Tables, também conhecidas como Second Level Address Translation (SLAT), são um método em que a CPU suporta uma camada adicional de paginação, transparente para os sistemas operacionais convidados. Sem suporte da CPU, elas são denominadas Shadow Page Tables. Com suporte da CPU, elas são denominadas Extended Page Tables (EPT).

:::quiz{src="08-03-bausteine.quiz.json"}:::