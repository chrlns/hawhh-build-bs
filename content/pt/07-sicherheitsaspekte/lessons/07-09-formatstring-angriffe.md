---
title: Ataques de format string
chapter: 07-sicherheitsaspekte
lesson: 07-09-formatstring-angriffe
order: 9
machine_translated: true
---
### Ataques de format string

Os ataques de format string exploram vulnerabilidades na implementação de funções como `printf`. Quando uma string de formato controlada pelo usuário é passada diretamente a uma tal função, um atacante pode usar especificadores de formato especiais como `%n` para sobrescrever locais de memória arbitrários.

Este tipo de ataque é especialmente insidioso, pois dispensa buffer overflow e frequentemente é mais difícil de detectar. Um tratamento cuidadoso das strings de formato e o uso de alternativas seguras como `snprintf` são contramedidas importantes.

### Ponteiros suspensos (Dangling Pointers)

Ponteiros suspensos surgem quando um ponteiro referencia uma área de memória que já foi liberada. Se essa área de memória for posteriormente realocada e preenchida com dados, o ponteiro suspenso pode ser usado para acessar ou manipular esses novos dados.

Este tipo de vulnerabilidade pode levar a erros sutis e difíceis de encontrar, que podem ser explorados por atacantes. Um gerenciamento de memória cuidadoso e o uso de técnicas como o «zeramento» de ponteiros após a liberação podem ajudar a evitar esses problemas.

### Ataques por injeção de comandos

Os ataques de injeção de comandos ocorrem quando entradas não confiáveis são incorporadas diretamente em comandos do sistema. Um exemplo clássico é o uso da função `system()` em C com entradas definidas pelo usuário.

Por exemplo, um programa que copia arquivos poderia ser implementado da seguinte forma:

```c
system("cp file1 file2");
```

Se um atacante obtiver controle sobre a entrada, ele poderia inserir comandos maliciosos:

```c
system("cp file1 file2; rm -rf /");
```

Isso executaria não apenas a função de cópia pretendida, mas também tentaria apagar todo o sistema de arquivos.

Para impedir esses ataques, os desenvolvedores jamais devem incorporar entradas não verificadas do usuário diretamente em comandos do sistema. Em vez disso, devem ser usadas APIs seguras, que permitam uma separação clara entre comandos e dados.

Em resumo, pode-se dizer que a exploração de falhas de segurança é um campo complexo e em constante evolução. Os sistemas operacionais modernos implementam uma grande variedade de mecanismos de proteção para dificultar esses ataques. Ainda assim, a vigilância de desenvolvedores e administradores de sistema permanece decisiva para proteger os sistemas contra novas técnicas de ataque em evolução.

:::quiz{src="07-09-formatstring-angriffe.quiz.json"}:::