---
title: Capabilities
chapter: 07-sicherheitsaspekte
lesson: 07-04-capabilities
order: 4
machine_translated: true
---
### Capabilities

As capabilities constituem uma abordagem alternativa ao controle de acesso, que se distingue das ACLs. Neste conceito, os direitos de acesso não são armazenados por objeto, mas por sujeito (processo ou usuário). Cada processo dispõe de uma lista de capabilities, que define suas operações permitidas sobre objetos específicos.

Uma vantagem essencial das capabilities reside em sua eficiência na execução. Como um processo transporta seus direitos de acesso diretamente consigo, não é necessário um pesquisador trabalhoso em ACLs. Isso pode levar a melhorias consideráveis de desempenho, especialmente em sistemas com verificações de acesso frequentes.

Além disso, as capabilities apoiam muito bem o princípio do encapsulamento de processos. Um processo só pode acessar os objetos para os quais possui explicitamente capabilities. Isso facilita a implementação do princípio do menor privilégio e pode aumentar a segurança do sistema como um todo.

No entanto, a abordagem de capabilities também traz desafios. Uma desvantagem essencial é a dificuldade de revogar ou modificar direitos de acesso sobre um objeto específico. Como os direitos são armazenados de forma descentralizada nos processos, tal alteração exige potencialmente o percurso e a atualização de todos os processos do sistema.

Apesar desses desafios, as capabilities são aplicadas em vários sistemas operacionais e arquiteturas de segurança modernas, frequentemente em combinação com outros mecanismos de controle de acesso. Elas oferecem, em especial em sistemas distribuídos e arquiteturas de microkernel, possibilidades interessantes para a implementação de controle de acesso granular.

A escolha entre ACLs e capabilities — ou uma combinação de ambas as abordagens — depende dos requisitos e das características específicos do respectivo sistema. Os sistemas operacionais modernos tendem a implementar estruturas flexíveis que suportam diferentes mecanismos de controle de acesso, permitindo assim um ajuste ótimo aos mais diversos requisitos de segurança.

:::quiz{src="07-04-capabilities.quiz.json"}:::