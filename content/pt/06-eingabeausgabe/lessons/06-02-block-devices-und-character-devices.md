---
title: Block Devices und Character Devices
chapter: 06-eingabeausgabe
lesson: 06-02-block-devices-und-character-devices
order: 2
machine_translated: true
---
### Block Devices und Character Devices

*Block Devices* transferem dados sempre em blocos, tipicamente em tamanhos de 512 a 32768 bytes. Uma característica essencial é o acesso aleatório a esses blocos de dados, uma vez que cada bloco é endereçável diretamente. Discos rígidos e SSDs são exemplos clássicos de Block Devices.

*Character Devices*, por outro lado, enviam ou recebem um fluxo contínuo de caracteres, que não são endereçáveis individualmente. Representantes típicos são mouses, teclados e dispositivos de rede. O acesso a um Character Device, por exemplo a leitura de um socket, ocorre caractere a caractere, sendo que em muitos pontos são (ou podem ser) utilizados buffers que também nos permitem processar os dados em blocos. Esses blocos, porém, não são endereçáveis e nós sempre recebemos apenas o próximo bloco.

É importante observar que essa divisão nem sempre é inequívoca. Alguns dispositivos, como pen drives USB, podem funcionar, dependendo do contexto, tanto como Block Device quanto como Character Device.

### Controladores e seu funcionamento

Os controladores são componentes essenciais na arquitetura de I/O, que funcionam como intermediários entre a unidade central de processamento e os dispositivos de entrada/saída. Eles podem estar integrados à placa-mãe, implementados como um cartão plug-in separado ou diretamente no próprio dispositivo. Suas principais tarefas incluem o controle e a supervisão dos dispositivos conectados.

Um controlador típico possui pelo menos duas interfaces: uma para a comunicação com o processador ou memória principal e outra para o controle do dispositivo específico. Além disso, os controladores costumam possuir uma memória interna (buffer) e registros especiais para controle e supervisão de status.

A comunicação entre o sistema operacional e os controladores ocorre por meio de vários mecanismos, que serão explicados mais detalhadamente na seção a seguir.

:::quiz{src="06-02-block-devices-und-character-devices.quiz.json"}:::