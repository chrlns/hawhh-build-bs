---
title: Conceitos de sistemas operacionais
chapter: 01-einfuehrung
lesson: 01-07-konzepte
order: 7
machine_translated: true
---
Os sistemas operacionais modernos baseiam-se em uma série de conceitos fundamentais que se desenvolveram ao longo do tempo. Eles formam a base para os sistemas de software complexos que usamos hoje. Nesta seção, examinaremos mais de perto os componentes mais importantes de um sistema operacional e suas funções.

### Componentes do sistema operacional

Um sistema operacional moderno consiste em vários componentes que trabalham juntos para gerenciar o hardware e fornecer uma interface para programas de aplicação. Os componentes principais incluem o kernel, a shell, os drivers e vários escalonadores (schedulers) ou gerenciadores.

O **kernel** forma a peça central do sistema operacional e opera no modo privilegiado de kernel com acesso direto ao hardware. Ele é responsável por tarefas básicas como gestão de processos, gerenciamento de memória e coordenação de operações de entrada/saída (I/O). O kernel garante que as diferentes partes do sistema trabalhem de forma suave e que os recursos sejam usados com eficiência.

:::info{title="Modo kernel e modo usuário"}
A alternância entre modo kernel e modo usuário é tarefa do kernel. No modo kernel, o código em execução tem, em princípio, acesso total ao hardware e pode influenciar todos os aspectos da execução de programas e do gerenciamento de memória. É facilmente compreensível que este modo não é destinado à execução de programas de aplicação. Para isso serve o modo usuário.

Em CPUs x86 (e também em outras arquiteturas) estão disponíveis diferentes níveis de proteção do Ring 0 (mais privilegiado) até o Ring 3 (menos privilegiado). Teoricamente, o sistema operacional poderia usar esses quatro níveis para definir diferentes classes de proteção para os processos. Na prática, todos os sistemas operacionais modernos usam apenas o Ring 0 (para o kernel) e o Ring 3 (para programas de aplicação). A alternância entre esses níveis custa um pouco de processamento na operação.
:::

A **shell** serve como interface do usuário e pode ser gráfica (GUI) ou baseada em linhas (interpretador de linha de comandos, console, veja a figura fish-shell). Ela recebe comandos do usuário, os interpreta e inicia ou interrompe processos de acordo. A shell desempenha um papel decisivo na interação entre usuário e sistema e oferece frequentemente ferramentas para o gerenciamento do sistema e a automação de tarefas.

:::image{src="images/fish-shell" alt="Uma shell baseada em texto" caption="Uma shell baseada em texto"}:::

Os **drivers** são componentes de software específicos que permitem a comunicação entre o sistema operacional e hardware específico. Eles abstraem a complexidade das interfaces de hardware e disponibilizam ao sistema operacional uma interface uniforme. Se o fabricante do hardware fornecer o driver, o sistema operacional não precisa se preocupar com os detalhes individuais do hardware específico, mas pode usar uma interface comum, por exemplo USB ou PCI.

Os **escalonadores (schedulers)** e vários **gerenciadores** são responsáveis pela atribuição e pelo gerenciamento eficientes de recursos do sistema, como tempo de CPU, memória principal e dispositivos de entrada/saída. Eles desempenham um papel decisivo na garantia do desempenho e da estabilidade do sistema.

:::quiz{src="01-07-konzepte.quiz.json"}:::