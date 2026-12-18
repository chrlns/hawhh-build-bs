---
title: Tipos de atacantes e suas motivações
chapter: 07-sicherheitsaspekte
lesson: 07-02-angreifertypen-und-ihre-motive
order: 2
machine_translated: true
---
### Tipos de atacantes e suas motivações

A diversidade dos possíveis atacantes e de suas motivações representa um desafio específico para a segurança de sistemas operacionais. Entre os possíveis atacantes contam-se:

- Atores criminosos
- Organizações governamentais (por exemplo, forças militares ou serviços de inteligência)
- Empresas
- Hackers (no sentido da ética hacker)

Interesses financeiros impulsionam frequentemente atores criminosos e, em alguns casos, também empresas. Interesses estratégicos estão frequentemente no centro das atividades de organizações governamentais e de empresas concorrentes. Hackers no sentido tradicional da ética hacker podem ser motivados por desafios intelectuais ou pelo desejo de revelar vulnerabilidades.

### Desafios na construção de sistemas seguros

O desenvolvimento de sistemas computacionais realmente seguros constitui um enorme desafio. Teoricamente, é possível verificar sistemas de software quanto à correção, mas na prática isso se mostra extremamente trabalhoso e frequentemente inviável.

A complexidade dos sistemas computacionais modernos leva a um comportamento não determinístico, o que dificulta a previsão e o controle de todos os possíveis estados do sistema. Além disso, a retrocompatibilidade exige frequentemente a manutenção de componentes mais antigos e possivelmente menos seguros. O esforço imenso que seria necessário para uma verificação completa excede, na maioria dos casos, os recursos disponíveis.

Como abordagem para esses desafios, consolidou-se o conceito de Trusted Computing Base (TCB). Este conceito visa minimizar a parte crítica para a segurança de um sistema e implementá-la e verificá-la com especial cuidado.

### Conceito de Trusted Computing Base

A Trusted Computing Base abrange todos os componentes de um sistema computacional que são essenciais para a sua segurança. Ela inclui elementos de hardware e de software que, em conjunto, formam a base para a aplicação da política de segurança do sistema.

O objetivo na implementação de uma TCB é manter o escopo dos componentes críticos para a segurança o menor possível. Isso facilita a verificação minuciosa e a proteção desses componentes. A TCB inclui tipicamente o kernel do sistema operacional, partes relevantes para a segurança do hardware (como, por exemplo, mecanismos de gerenciamento de memória) e serviços básicos de segurança.

Um aspecto essencial da TCB é que todas as decisões de segurança devem ser tomadas ou aplicadas pelos seus componentes. Cada parte do sistema fora da TCB é considerada potencialmente insegura e não pode ter influência sobre decisões críticas para a segurança.

A implementação de uma TCB eficaz exige planejamento e projeto cuidadosos. Devem ser definidas interfaces claras entre a TCB e o restante do sistema, e a integridade da TCB deve ser garantida a todo momento. Em sistemas modernos, são frequentemente empregados mecanismos de segurança baseados em hardware, como Trusted Platform Modules (TPM), para proteger e verificar a integridade da TCB.

:::quiz{src="07-02-angreifertypen-und-ihre-motive.quiz.json"}:::