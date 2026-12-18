---
title: Ameaças e fundamentos da segurança de sistemas operacionais
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
machine_translated: true
---
## Visão geral

No mundo interligado e digitalizado, os aspectos de segurança dos sistemas operacionais ocupam um papel central. Eles formam a base para a proteção de dados, a integridade dos sistemas e a disponibilidade de serviços. Este capítulo dedica-se à temática da segurança de sistemas operacionais.

Começamos com uma visão geral do cenário de ameaças e da motivação de vários tipos de atacantes. Essa análise nos leva à questão fundamental de se é possível, de fato, construir sistemas completamente seguros. Nesse contexto, é apresentado o conceito de Trusted Computing Base.

Um ponto central do capítulo são os mecanismos de controle de acesso e gerenciamento de recursos. Examinamos os conceitos de domínios de proteção, listas de controle de acesso (ACL) e capabilities, que permitem aos sistemas operacionais controlar e monitorar com precisão o acesso a recursos críticos.

A autenticação de usuários representa mais um componente da segurança do sistema. Analisamos diferentes métodos de autenticação, desde os métodos clássicos com senha, passando por técnicas como senhas de uso único e procedimentos challenge-response, até abordagens biométricas e padrões modernos como o WebAuthn.

Por fim, dedicamo-nos à análise de falhas de segurança específicas e técnicas de ataque. Consideramos ataques de buffer overflow, ataques de code-reuse e métodos mais sutis como os ataques de format string. Discutimos também contramedidas como proteção de execução de dados (DEP) e Endereçamento Aleatório do Layout (Address Space Layout Randomization), implementadas pelos sistemas operacionais modernos para dificultar esse tipo de ataque.

A segurança dos sistemas operacionais é de grande importância para a integridade e a confiabilidade dos sistemas de TI modernos. Os sistemas operacionais formam a base para todas as aplicações e serviços construídos sobre eles, razão pela qual sua segurança desempenha um papel central na segurança geral de um sistema. A motivação para se dedicar intensamente à segurança de sistemas operacionais resulta das diversas ameaças a que os sistemas de TI estão expostos.

Essas ameaças podem ser divididas em três categorias principais, que correspondem diretamente aos objetivos fundamentais de proteção da segurança de TI: confidencialidade, integridade e disponibilidade. O risco de divulgação de dados confidenciais ameaça a confidencialidade, enquanto a possibilidade de manipulação de dados compromete a integridade. Ataques que visam a negação de serviço (Denial of Service) ameaçam a disponibilidade de sistemas e serviços.

Para enfrentar essas ameaças de forma eficaz, é essencial implementar mecanismos de proteção robustos nos sistemas operacionais. Esses mecanismos devem ser capazes de controlar com precisão o acesso a recursos e garantir uma autenticação confiável de usuários. Além disso, é de grande importância evitar erros típicos de software, que podem levar a falhas de segurança e vulnerabilidades em software próximo ao sistema.

:::quiz{src="07-01-bedrohungen-grundlagen.quiz.json"}:::