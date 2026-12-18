---
title: Mecanismos de autenticação
chapter: 07-sicherheitsaspekte
lesson: 07-05-authentifizierung
order: 5
machine_translated: true
---
A autenticação de usuários garante que apenas pessoas autorizadas recebam acesso a sistemas e recursos. Nesta seção são apresentados diferentes mecanismos de autenticação, que se baseiam em princípios distintos: algo que o usuário sabe, possui ou é.

:::image{src="../media/authentifizierung-faktoren.svg" alt="Três categorias da autenticação: o que se sabe (senha, PIN), o que se possui (cartão com chip, token, smartphone), o que se é (biometria)" caption="As três categorias de autenticação e os procedimentos típicos"}:::

### Proteção por senha

A proteção por senha continua sendo um dos métodos de autenticação mais difundidos. Os usuários se identificam mediante a entrada de um nome de usuário e de uma senha correspondente. Apesar de sua simplicidade e difusão, esta abordagem apresenta algumas fraquezas inerentes.

Um problema principal da proteção por senha reside na tendência humana de escolher senhas fracas ou de fácil adivinhação. Além disso, os usuários tendem a reutilizar senhas em vários sistemas, o que compromete ainda mais a segurança. O esquecimento dos usuários constitui outro desafio, que frequentemente leva a práticas inseguras, como anotar senhas.

Para enfrentar esses problemas, os sistemas modernos recorrem frequentemente a políticas de senhas, que estabelecem requisitos mínimos de complexidade e comprimento das senhas. Adicionalmente, são implementados mecanismos como a autenticação de dois fatores para aumentar a segurança.

### Senhas de uso único (One-Time-Passwords)

As senhas de uso único (OTP) representam uma melhoria em relação às senhas estáticas, ao utilizar uma nova senha única para cada autenticação. Uma abordagem clássica para isso é o método de Lamport, que se baseia em uma cadeia de hash unidirecional.

No método de Lamport, escolhe-se inicialmente uma senha secreta «s» e define-se um número $n$ de senhas de uso único desejadas. As senhas de uso único são então geradas pela aplicação repetida de uma função hash criptográfica $f$:

- $P_n = f(f(f(f(s))))$
- $P_{n-1} = f(f(f(s)))$
- $P_{n-2} = f(f(s))$
- ...

Em cada autenticação, a próxima senha da cadeia é utilizada e subsequentemente descartada. Este procedimento oferece maior segurança do que senhas estáticas, pois mesmo com a interceptação de uma senha não são possíveis inferências sobre as senhas futuras.

Vamos analisar o procedimento com um exemplo simples: em vez de uma senha textual, usamos apenas números e nossa função hash é muito simples (e definitivamente não criptograficamente segura). Escolhemos $f(x) = (3 x^2 + 5) \mod 11$ e queremos gerar três senhas ($n=3$). Como senha inicial secreta, tomamos o número $13$.

Calculamos, portanto, três senhas de uso único:

- $P_1 = f(13) = (3\cdot 13^2 + 5) \mod 11 = 6$
- $P_2 = f(f(13)) = f(P_1) = f(6) = 3$
- $P_3 = f(P_2) = 10$

Para a autenticação, usa-se agora a senha com o maior número. Assim que ela foi utilizada com sucesso, é descartada. Um atacante não se beneficia da interceptação da senha, pois para isso teria que quebrar a função hash (criptográfica). (Em nosso exemplo, isso seria trivial.)

:::quiz{src="07-05-authentifizierung.quiz.json"}:::