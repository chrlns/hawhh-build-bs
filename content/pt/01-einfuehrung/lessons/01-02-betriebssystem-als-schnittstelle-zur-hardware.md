---
title: Sistema operacional como interface para o hardware
chapter: 01-einfuehrung
lesson: 01-02-betriebssystem-als-schnittstelle-zur-hardware
order: 2
machine_translated: true
---
### Sistema operacional como interface para o hardware

O sistema operacional funciona como camada intermediária entre o hardware físico e o software de aplicação. Ele cumpre, nesse processo, as seguintes funções:

- Abstração dos detalhes complexos do hardware
- Fornecimento de uma interface de programação padronizada (API) para aplicações
- Gerenciamento do acesso aos recursos de hardware
- Coordenação de requisitos concorrentes de diferentes aplicações
- Simplificação do uso do hardware para programas de aplicação
- Fornecimento de uma interface uniforme para diferentes componentes de hardware
- Possibilitação da portabilidade de software entre diferentes plataformas de hardware

Na estrutura de um sistema de computador, o sistema operacional situa-se entre o hardware (incluindo BIOS/firmware) e os programas de aplicação. Ele forma assim uma camada intermediária essencial, que oculta a complexidade do hardware subjacente das aplicações e dos usuários.

:::image{src="../media/rechner-schichten.svg" alt="Modelo de camadas: programas de aplicação sobre o sistema operacional sobre o hardware, acesso apenas por meio de chamadas de sistema" caption="O sistema operacional como camada intermediária entre hardware e aplicações"}:::
Os programas de aplicação precisam ser capazes de usar o hardware do sistema de computador; caso contrário, eles nem poderiam ser executados. Para que esses programas de aplicação não precisem ser adaptados com grande esforço ao hardware mais diverso, o sistema operacional oferece interfaces padronizadas para os programas de aplicação.

Um exemplo: Um editor de texto quer carregar um arquivo e por isso chama a função de sistema `open` seguida de `read`. O arquivo desejado é aberto e o conteúdo é devolvido ao editor de texto.

Sem as duas funções de sistema, um editor de texto teria de fazer, no mínimo, o seguinte: identificar o disco físico com base no caminho do arquivo (por exemplo, um SSD), então comunicar ao controlador do SSD que o primeiro bloco do sistema de arquivos deve ser lido, esperar até que o bloco tenha sido carregado, procurar o bloco após o bloco do diretório, subdiretório, etc., descobrir quais blocos de dados pertencem ao arquivo, instruir o controlador do SSD a ler esses blocos, etc.

Em paralelo, seria preciso garantir que o ponteiro do mouse se mova enquanto o usuário impaciente espera pelo carregamento do arquivo, e muito mais.

Você vê: o sistema operacional tira das aplicações uma boa dose de trabalho chato! Ele funciona como uma espécie de «máquina estendida» (Tanenbaum 1995, p. 5), que faz com que o computador apareça para as aplicações e usuários como uma unidade abstrata e mais fácil de manejar. Ele oculta a complexidade e a individualidade das interfaces de hardware atrás de interfaces de sistema operacional simplificadas e unificadas. Isso torna o computador em uma «black box», cuja complexidade interna permanece em grande parte invisível para o usuário e para os programas de aplicação.

Programas de aplicação assim também podem ser portados de forma comparativamente simples de um sistema operacional para outro, desde que as interfaces permaneçam (em grande parte) iguais. A API POSIX é uma tal interface padronizada de sistema operacional, usada principalmente em sistemas semelhantes a Unix. Ela define em particular chamadas de sistema e funções de shell.

:::quiz{src="01-02-betriebssystem-als-schnittstelle-zur-hardware.quiz.json"}:::