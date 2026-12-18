---
title: WebAuthn e Passkeys
chapter: 07-sicherheitsaspekte
lesson: 07-07-webauthn-und-passkeys
order: 7
machine_translated: true
---
### WebAuthn e Passkeys

O WebAuthn (Web Authentication) é um padrão moderno para autenticação na web, desenvolvido pela FIDO Alliance e pelo World Wide Web Consortium (W3C). Ele permite logins seguros e sem senha por meio de forte autenticação multifator.

O conceito de Passkeys baseia-se no WebAuthn e constitui uma implementação de fácil uso. Os Passkeys funcionam segundo o princípio da criptografia de chave pública:

1. No registro, o autenticador (por exemplo, um smartphone ou uma chave de segurança específica) gera um par de chaves.
2. A chave pública é enviada ao serviço e vinculada à conta do usuário.
3. A chave privada permanece armazenada com segurança no dispositivo do usuário.
4. No login, o serviço solicita uma assinatura, criada com a chave privada e verificada com a chave pública.

As vantagens do WebAuthn e dos Passkeys são variadas:

- Maior segurança: proteção contra phishing, roubo de senhas e reutilização de senhas
- Melhor usabilidade: login mais simples e mais rápido, sem a necessidade de memorizar senhas complexas
- Proteção de dados: minimização do risco de vazamento de dados, pois nenhuma informação sensível de login é armazenada em servidores

A implementação do WebAuthn e dos Passkeys representa uma autenticação relativamente mais segura e mais amigável ao usuário. Ela combina as vantagens da autenticação por posse (o dispositivo do usuário) com métodos biométricos ou PINs para o desbloqueio local, o que permite uma autenticação multifator robusta.

Em resumo, pode-se dizer que os sistemas operacionais e as aplicações modernas recorrem cada vez mais a uma combinação de diferentes mecanismos de autenticação para alcançar um equilíbrio ótimo entre segurança e usabilidade. A escolha do método adequado depende dos requisitos específicos do sistema, da necessidade de segurança e do contexto de uso.

:::quiz{src="07-07-webauthn-und-passkeys.quiz.json"}:::