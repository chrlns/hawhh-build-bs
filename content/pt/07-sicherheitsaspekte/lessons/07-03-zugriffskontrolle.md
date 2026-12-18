---
title: Controle de acesso e gerenciamento de recursos
chapter: 07-sicherheitsaspekte
lesson: 07-03-zugriffskontrolle
order: 3
machine_translated: true
---
O controle eficaz do acesso a recursos e seu gerenciamento são aspectos fundamentais da segurança de sistemas operacionais. Nesta seção são tratados três conceitos centrais: domínios de proteção, listas de controle de acesso e capabilities. Esses mecanismos formam a base para a implementação de políticas de segurança em sistemas operacionais modernos.

### Domínios de proteção

Os domínios de proteção constituem um conceito para estruturar e controlar direitos de acesso em sistemas operacionais. Um domínio pode ser definido como um conjunto de pares (objeto, direitos), em que cada par especifica um objeto específico e um subconjunto de operações que podem ser executadas sobre esse objeto.

Na prática, costuma-se configurar um próprio domínio de proteção para cada usuário, que determina quais ações esse usuário pode executar. Uma característica essencial dos domínios de proteção é que um processo é sempre executado dentro de um determinado domínio de proteção. Isso permite um controle granular dos direitos de acesso no nível do sistema.

Um exemplo didático de implementação de domínios de proteção encontra-se em sistemas baseados em UNIX (incluindo Linux). Aqui, um domínio é definido pela combinação de User ID (UID) e Group ID (GID). No processo de login, essas IDs são atribuídas ao usuário, respectivamente ao shell do usuário. Os processos herdam esses valores, que são então utilizados para a verificação dos direitos de acesso.

O uso de domínios de proteção permite que os sistemas operacionais implementem o princípio do menor privilégio (Principle of Least Privilege). Segundo esse princípio, cada processo deve ser equipado apenas com os direitos mínimos necessários para cumprir suas tarefas. Isso reduz significativamente o potencial dano em caso de comprometimento.

### Listas de controle de acesso (Access Control Lists)

As listas de controle de acesso (ACLs) constituem um mecanismo flexível para implementar controles de acesso de granularidade fina. Nesta abordagem, mantém-se uma lista para cada objeto a ser protegido, que determina quais sujeitos (processos ou usuários que acessam) têm quais direitos sobre o objeto.

Uma vantagem essencial das ACLs reside em sua flexibilidade. Elas permitem a definição de direitos de acesso muito específicos, que podem ir além dos clássicos direitos de leitura, escrita e execução (RWX). Isso permite ajustar com precisão os direitos de acesso aos requisitos de sistemas e aplicações complexos.

Além disso, as ACLs apoiam o conceito de controle de acesso baseado em funções (Role-Based Access Control, RBAC). Aqui, direitos de acesso podem ser atribuídos não apenas a usuários individuais, mas também a grupos ou papéis. Isso simplifica consideravelmente a gestão dos direitos de acesso em grandes organizações, pois os usuários podem simplesmente receber papéis atribuídos, em vez de ser necessário definir direitos individuais para cada usuário e cada objeto.

*[em andamento]*

Apesar de sua flexibilidade, as ACLs também têm desvantagens. A gestão de ACLs pode se tornar complexa com um grande número de objetos e usuários. Além disso, a verificação de direitos de acesso em ACLs extensas pode levar a perdas de desempenho, pois para cada acesso a lista correspondente precisa ser percorrida.