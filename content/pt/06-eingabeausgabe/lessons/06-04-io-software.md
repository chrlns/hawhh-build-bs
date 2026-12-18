---
title: Fundamentos do software de I/O
chapter: 06-eingabeausgabe
lesson: 06-04-io-software
order: 4
machine_translated: true
---
O software de entrada e saída forma uma interface entre o hardware e os programas de aplicação em um sistema operacional. Ele abstrai a complexidade do hardware subjacente e oferece uma interface uniforme para os programas de aplicação, ao mesmo tempo em que garante o uso eficiente dos recursos.

### Objetivos e camadas do software de entrada/saída

Os objetivos primários do software de entrada/saída incluem:

- Fornecimento de uma interface uniforme ao hardware, para simplificar a programação
- Gerenciamento eficiente dos recursos e possibilidade de acessos paralelos
- Garantia dos aspectos de segurança
- Otimização da utilização dos dispositivos, minimizando ao mesmo tempo a carga sobre recursos centrais como CPU e memória

O software de entrada/saída é dividido em várias camadas, em que cada camada cumpre tarefas específicas e se apoia nas camadas inferiores. Uma arquitetura em camadas típica poderia ser a seguinte:

De baixo para cima:
1. Camada de hardware (dispositivos físicos e controladores)
2. Interrupt handler
3. Driver
4. Software de I/O independente de dispositivo
5. Processos de usuário e aplicações

:::image{src="../media/io-schichten.svg" alt="Modelo de camadas do software de E/A: aplicação, camada independente de dispositivo, driver, controlador, dispositivo físico" caption="As camadas do software de entrada/saída, de cima para baixo"}:::

### Interrupções e seu tratamento

As interrupções são interrupções assíncronas do fluxo normal de execução da CPU e desempenham um papel central no gerenciamento eficiente de operações de I/O. O fluxo de um tratamento de interrupção inclui tipicamente as seguintes etapas:

1. Um dispositivo sinaliza uma interrupção por meio do Programmable Interrupt Controller (PIC).
2. A CPU interrompe sua execução atual e salva seu estado.
3. O interrupt handler correspondente é executado.
4. Após a conclusão do tratamento, o estado da CPU é restaurado.
5. A execução normal é retomada.

As interrupções permitem que o sistema operacional reaja rapidamente a eventos, sem precisar consultar constantemente o status dos dispositivos (polling).

### Drivers

Drivers são componentes de software especiais que funcionam como interface entre o sistema operacional e dispositivos de hardware específicos. Eles têm as seguintes principais tarefas:

- Inicialização do dispositivo de E/A na inicialização do sistema
- Preparação e ativação de operações de E/A
- Reação a interrupções de dispositivos
- Tratamento de erros

Drivers podem ser implementados como processos próprios ou como funções internas do sistema operacional. Sua integração no sistema operacional pode ocorrer por meio de integração no kernel, carregamento na inicialização do sistema ou carregamento dinâmico em tempo de execução.

No Linux, drivers são frequentemente implementados como módulos do kernel. Um tal módulo pode ser carregado no kernel em execução com os comandos `insmod` ou `modprobe`.

### Conceito de E/A do UNIX

O conceito de E/A do UNIX é caracterizado por simplicidade e consistência comparáveis. As características essenciais são:

- Integração de todos os dispositivos no sistema de arquivos como *special files* (no diretório `/dev/`)
- Uso de funções padrão como `open()`, `close()`, `read()`, `write()` para o acesso a dispositivos
- Função adicional `ioctl()` para operações específicas de dispositivos
- Acesso por meio de i-nodes especiais com Major e Minor Device Numbers para identificação do tipo e da instância do dispositivo

:::quiz{src="06-04-io-software.quiz.json"}:::