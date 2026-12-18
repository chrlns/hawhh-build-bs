---
title: Fundamentos do hardware de I/O
chapter: 06-eingabeausgabe
lesson: 06-01-io-hardware
order: 1
machine_translated: true
---
## Visão geral

As operações de entrada e saída constituem a interface entre o mundo abstrato das aplicações de software e a realidade física dos componentes de hardware. Este capítulo dedica-se à interação complexa entre o sistema operacional, o software de aplicação e os diversos dispositivos de entrada e saída de um sistema computacional.

Começamos com uma consideração do hardware de I/O fundamental. Aqui, distinguimos entre dispositivos orientados a blocos e dispositivos orientados a caracteres, e examinamos o papel dos controladores como intermediários entre o sistema operacional e os dispositivos periféricos. Atenção especial será dada às diversas técnicas de acesso, incluindo o acesso baseado em portas, o Memory-Mapped I/O e o Direct Memory Access (DMA).

Em seguida, dedicamo-nos aos aspectos do lado do software do gerenciamento de entrada e saída. Analisamos os objetivos e a arquitetura em camadas do software de I/O e consideramos diferentes estratégias de implementação, como a entrada/saída programada e a entrada/saída controlada por interrupções. O papel central dos drivers e o conceito de E/A do UNIX também serão discutidos em detalhes.

Depois, damos uma olhada em alguns componentes de hardware que são de especial importância para a entrada e saída. Isso inclui memórias não voláteis, tanto na forma de discos rígidos mecânicos quanto de unidades de estado sólido (SSD) modernas, bem como relógios e timers, que são indispensáveis para o controle baseado em tempo do sistema operacional. Na área dos dispositivos de saída, consideramos tanto a saída tradicional em modo de texto quanto interfaces gráficas modernas e a arquitetura complexa das placas de vídeo modernas.

Por fim, dedicamo-nos aos desafios do escalonamento de I/O e às estratégias de otimização que os sistemas operacionais modernos utilizam para garantir um uso eficiente e justo dos recursos de entrada e saída.

A entrada e saída (I/O) é um componente elementar de qualquer sistema computacional e permite a interação entre o computador e seu ambiente. O sistema operacional desempenha aqui um papel central como gerenciador do hardware, inicializando-o, controlando os acessos e garantindo uma distribuição segura e justa dos recursos.

### Dispositivos de entrada e saída

Os dispositivos de entrada e saída podem ser divididos em diferentes classes do ponto de vista da programação. Entre os dispositivos de entrada, contam-se, por exemplo, periféricos como teclados, mouses e sensores, enquanto monitores, impressoras e braços robóticos representam dispositivos de saída típicos (ok, braços robóticos talvez ainda não sejam tão típicos). Dispositivos de armazenamento como discos rígidos ou DVDs podem ser usados tanto para entrada quanto para saída. Uma divisão grosseira distingue entre dispositivos orientados a blocos (Block Devices) e dispositivos orientados a caracteres (Character Devices), havendo também dispositivos que não podem ser atribuídos de forma inequívoca a uma dessas categorias.

:::quiz{src="06-01-io-hardware.quiz.json"}:::