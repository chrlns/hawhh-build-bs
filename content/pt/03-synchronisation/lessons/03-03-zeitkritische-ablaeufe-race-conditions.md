---
title: Fluxos sensíveis ao tempo (Race Conditions)
chapter: 03-synchronisation
lesson: 03-03-zeitkritische-ablaeufe-race-conditions
order: 3
machine_translated: true
---
### Fluxos sensíveis ao tempo (Race Conditions)

Uma *race condition* ocorre quando o resultado de uma operação depende da sequência temporal ou do momento (timing) de outros eventos incontroláveis. Em ambientes multiprocessador ou multithreading, race conditions podem levar a comportamentos imprevisíveis e inconsistências de dados.

Um exemplo típico de race condition é a incrementação simultânea de uma variável compartilhada por várias threads. Se a operação não for atômica, podem ocorrer resultados incorretos.

Um exemplo:
Suponhamos que temos uma conta bancária com um saldo de 100 euros. Duas pessoas (processos), Alice e Bob, ambas com acesso à conta, tentam simultaneamente sacar 50 euros.

O saque é feito em dois passos:

1. Verificação do saldo: se o saldo for suficiente, o saque é aprovado.
2. Atualização do saldo: o saldo é reduzido do valor sacado.

Agora acontece o seguinte:

- Alice verifica o saldo e vê que há 100 euros. Ela aprova o saque de 50 euros.
- Antes que Alice possa atualizar o saldo, Bob verifica o saldo e também vê 100 euros. Ele também aprova o saque de 50 euros.
- Alice atualiza o saldo para 50 euros ($100 - 50 = 50$).
- Bob atualiza o saldo para 50 euros ($100 - 50 = 50$), sem saber que Alice já sacou 50 euros.

O resultado é que o saldo passa a ser de 50 euros, embora tenham sido sacados 100 euros no total. Esse é um exemplo clássico de race condition, em que dois processos (Alice e Bob) acessam simultaneamente um recurso compartilhado (a conta bancária) e os resultados são inconsistentes.

Para evitar race conditions, é necessário usar mecanismos de sincronização como mutexes, semáforos ou operações atômicas, que examinaremos mais detalhadamente mais adiante. Esses mecanismos garantem que seções críticas do código sejam executadas em uma ordem controlada e previsível.

A detecção e a correção de race conditions estão entre os maiores desafios no desenvolvimento de sistemas concorrentes. Ferramentas de desenvolvimento modernas e análises estáticas de código podem ajudar a identificar potenciais race conditions precocemente.

:::quiz{src="03-03-zeitkritische-ablaeufe-race-conditions.quiz.json"}:::