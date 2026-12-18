---
title: Observações sobre componentes individuais de hardware
chapter: 06-eingabeausgabe
lesson: 06-05-hardware-komponenten
order: 5
machine_translated: true
---
A consideração de componentes específicos de hardware é importante para a compreensão dos sistemas operacionais modernos, uma vez que esses componentes influenciam de forma decisiva o desempenho e a funcionalidade do sistema como um todo. Nesta seção, dedicamo-nos a memórias não voláteis, relógios e timers, bem como a dispositivos de saída, e discutimos sua importância para os sistemas operacionais.

### Memórias não voláteis

As memórias não voláteis formam a espinha dorsal do armazenamento persistente de dados em sistemas computacionais. Elas podem ser divididas grosseiramente em duas categorias: discos rígidos mecânicos e unidades de estado sólido (SSDs).

#### Discos rígidos mecânicos

Os discos rígidos mecânicos, também conhecidos como Hard Disk Drives (HDDs), baseiam-se em discos magnéticos rotativos. O acesso aos dados ocorre por meio de cabeçotes de leitura/gravação móveis, o que resulta em tempos de acesso e taxas de transferência característicos, limitados pela mecânica.

O acesso a discos rígidos exige algoritmos complexos, que devem levar em conta fatores como posição da pista, número do setor e movimento dos cabeçotes. Os sistemas operacionais frequentemente implementam algoritmos de escalonamento como SCAN ou C-SCAN para otimizar a eficiência dos acessos ao disco rígido.

#### Unidades de estado sólido (SSDs)

As unidades de estado sólido representam uma geração mais recente de mídias de armazenamento, baseadas em tecnologia de memória flash. Ao contrário dos HDDs, os SSDs não possuem partes móveis, o que resulta em tempos de acesso bem menores e taxas de transferência mais altas.

Os SSDs oferecem acesso aleatório a dados, o que simplifica a implementação de mecanismos de acesso. Eles representam, porém, novos desafios para o sistema operacional, especialmente na área do wear leveling. Como as células de memória nos SSDs apresentam um número limitado de ciclos de escrita, algoritmos do controlador devem garantir uma distribuição homogênea dos acessos de escrita para maximizar a vida útil da mídia.

### Relógios e timers

Relógios e timers são de importância decisiva para os seguintes aspectos do sistema operacional:

- Escalonamento de processos: as fatias de tempo dos processos são controladas por timers.
- Gerenciamento de tempos de espera por recursos de hardware
- Controle da taxa de atualização em saídas gráficas
- Sincronização de processos e threads
- Balanceamento de filas de espera no sistema

Os sistemas operacionais distinguem entre tempo absoluto (tempo do sistema) e tempo relativo (intervalos de tempo para operações específicas).

#### Implementação no Linux

No kernel Linux, o tempo é medido primariamente por meio da interrupção do timer do sistema. Essa interrupção é acionada com uma frequência fixa, chamada de *tick rate*, definida pela constante HZ. Valores típicos de HZ ficam entre 100 e 1000 Hz, dependendo da arquitetura e da configuração do sistema.

A interrupção do timer cumpre várias tarefas importantes:

- Atualização do uptime do sistema e do relógio do sistema
- Balanceamento das run queues em sistemas multiprocessadores
- Verificação das fatias de tempo dos processos e iniciação de trocas de tarefa
- Acionamento de outros timers baseados em software
- Atualização de estatísticas do sistema

A escolha da tick rate ótima é um compromisso entre a precisão da medição do tempo e o overhead do sistema causado por interrupções frequentes. Com uma tick rate alta, os timers funcionam com mais precisão e o sistema reage de forma mais interativa a entradas externas; a vazão geral, porém, será menor devido ao maior overhead de interrupções. Com uma tick rate baixa, os timers tornam-se progressivamente menos precisos e o sistema deixa de reagir de forma tão interativa. Em compensação, a vazão geral para processos intensivos em cálculo será maior.

:::quiz{src="06-05-hardware-komponenten.quiz.json"}:::