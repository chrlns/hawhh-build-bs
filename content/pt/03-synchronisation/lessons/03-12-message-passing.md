---
title: Message Passing
chapter: 03-synchronisation
lesson: 03-12-message-passing
order: 12
machine_translated: true
---
Message Passing é um paradigma de comunicação no qual processos ou threads compartilham dados por meio da troca de mensagens. Ao contrário das abordagens de memória compartilhada (shared memory) (vem mais adiante), o message passing permite uma separação clara dos espaços de endereçamento e é especialmente adequado para sistemas distribuídos.

As operações básicas do message passing são:

- `send(destination, &message)`: envia uma mensagem a um destinatário específico
- `receive(source, &message)`: recebe uma mensagem de um remetente específico

O message passing é vantajoso porque a comunicação se resume a enviar e receber mensagens de forma clara e ele escala bem mesmo com muitos participantes da comunicação.

### Comportamento de sincronização

O comportamento de sincronização no message passing pode ser dividido em quatro categorias:

1. Envio bloqueante: o remetente é bloqueado até que a mensagem tenha sido confirmada pelo destinatário.
2. Envio não bloqueante: o remetente continua sua execução assim que a mensagem foi enviada.
3. Recebimento bloqueante: o destinatário é bloqueado até que uma mensagem chegue.
4. Recebimento não bloqueante: o destinatário verifica se há mensagens recebidas e continua sua execução, independentemente de haver uma mensagem disponível.

A escolha do comportamento de sincronização depende dos requisitos específicos da aplicação e influencia o desempenho e o comportamento do sistema.

### Endereçamento

No endereçamento do message passing, distingue-se entre endereçamento direto e indireto:

- Endereçamento direto: o remetente especifica explicitamente o destinatário da mensagem. Isso exige que o remetente conheça a identidade do destinatário.
- Endereçamento indireto: as mensagens são enviadas a uma estação intermediária (por exemplo, uma caixa de correio (mailbox) ou uma porta), da qual podem ser retiradas pelo destinatário. Isso permite o desacoplamento entre remetente e destinatário.

O endereçamento indireto pode assumir várias formas:

- Relação n:m: caixa de correio genérica com acesso arbitrário
- Relação n:1: porta (apenas um destinatário pode acessar)
- Relação 1:m: comunicação por broadcast
- Relação 1:1: pipe (mensagem como fluxo de bytes)

O message passing pode ser implementado de várias maneiras; em Java, por exemplo, isso poderia ser realizado por meio de pipes, que examinaremos em detalhes na seção seguinte.

:::quiz{src="03-12-message-passing.quiz.json"}:::