---
title: Procedimento challenge-response
chapter: 07-sicherheitsaspekte
lesson: 07-06-challenge-response-verfahren
order: 6
machine_translated: true
---
### Procedimento challenge-response

Nos procedimentos challenge-response, o servidor envia um desafio (challenge) ao cliente, que deve reagir a ele com uma resposta correspondente (response).

Um exemplo simples de tal procedimento poderia ser o seguinte:

1. O cliente escolhe um algoritmo secreto, por exemplo, $f(x) = x^2$.
2. No momento do login, o servidor escolhe um número aleatório, por exemplo, $x = 7$, e calcula $f(7) = 7^2 = 49$.
3. O servidor envia o challenge $y_1 = 7$ ao cliente.
4. O cliente, que conhece o algoritmo, também calcula $f(7) = 7^2 = 49$.
5. O cliente envia a response $y_2 = 49$ ao servidor.
6. O servidor compara a response $y_2$ com o valor esperado pré-calculado no passo 2, $f(7) = 49$, e concede o acesso em caso de correspondência.

Na prática, são naturalmente usadas funções mais complexas, frequentemente funções hash criptográficas, que podem variar conforme o horário do dia ou outros fatores. Este procedimento oferece a vantagem de que o segredo em si (o algoritmo) nunca é transmitido pela rede.

### Autenticação por posse

Na autenticação por posse, o acesso é concedido quando o usuário está em posse física de um determinado dispositivo ou token. Um exemplo típico são os smartcards.

Os smartcards contêm um microchip integrado, capaz de realizar operações criptográficas. Na autenticação, o sistema comunica-se com o smartcard, de forma semelhante ao procedimento challenge-response. A vantagem reside no fato de que a chave privada nunca deixa o smartcard, o que aumenta a segurança.

Implementações deste conceito incluem também chaves de segurança de hardware ou o uso de smartphones como dispositivos de autenticação.

### Autenticação biométrica

A autenticação biométrica utiliza características físicas ou comportamentais únicas para a identificação de usuários. Entre as características biométricas comuns estão:

- Impressões digitais
- Reconhecimento facial
- Padrões de íris
- Perfis de voz
- Geometria da mão
- Análise de marcha

Os procedimentos biométricos oferecem a vantagem de não poderem ser esquecidos ou perdidos como senhas ou tokens. No entanto, também trazem desafios próprios, como a necessidade de hardware específico para a captura das características e preocupações éticas quanto ao armazenamento e processamento de dados biométricos.

Outro aspecto importante é a imutabilidade das características biométricas: enquanto uma senha comprometida pode simplesmente ser alterada, isso não é possível no caso de uma impressão digital. Portanto, os sistemas biométricos devem ser especialmente bem protegidos contra falsificações e ataques de repetição (replay).

:::quiz{src="07-06-challenge-response-verfahren.quiz.json"}:::