---
title: Threads
chapter: 02-prozesse
lesson: 02-05-threads
order: 5
machine_translated: true
---
As threads, também denominadas «processos leves», representam uma outra abstração nos sistemas operacionais modernos. Uma thread pode ser definida como um subprocesso independente, que decorre dentro de um processo normal (programa). Diferentemente de processos completos, todas as threads de um processo compartilham o mesmo espaço de endereços, o que lhes permite acessar variáveis e recursos comuns. Cada thread possui seu próprio contador de programa, pilha (stack) e informações de estado, o que é chamado de seu próprio «fluxo de execução» (daí também o termo *thread*).

### Diferenças entre processos e threads

As threads têm algumas vantagens em relação aos processos:

- Programação simplificada de ações paralelas dentro de um programa de aplicativo: em muitas linguagens de programação é mais simples iniciar novas threads dentro do processo e trabalhar com elas (por exemplo, a classe `Thread` em Java).
- Cooperação eficiente por meio da memória compartilhada do processo: como todas as threads compartilham o espaço de endereços do processo superior, variáveis, por exemplo, podem ser usadas em conjunto. Mesmo que estruturas de sincronização tenham de ser empregadas aqui, esse tipo de cooperação é mais eficiente para muitos problemas do que no nível de processos (por exemplo, por meio de pipes).
- Execução acelerada de ações paralelas pela criação e pelo encerramento de threads mais rápidos em comparação com processos: como na criação de threads menos áreas de memória precisam ser reservadas (apenas a pilha), a criação de threads é frequentemente mais rápida do que a de novos processos.
- Troca mais rápida entre threads de um processo do que entre processos diferentes: a troca de contexto entre threads de um processo é um pouco mais rápida, pois no processador, em essência, apenas o contador de programa, o ponteiro de pilha e os outros registradores precisam ser trocados.

Embora threads e processos representem ambos unidades de execução, ainda há estes aspectos a observar:

- Uso de recursos: Um processo é um contêiner de recursos e pode conter várias threads. As threads dentro de um processo compartilham esses recursos, incluindo o espaço de endereços, arquivos abertos e recursos do sistema.
- Isolamento: Os processos oferecem um isolamento mais forte, pois um erro em um processo em regra não afeta diretamente outros processos. Nas threads, um erro em uma thread pode comprometer todo o processo.

Uma analogia útil para ilustrar a relação entre processos e threads é a comparação com uma casa (processo) e seus habitantes (threads). A casa disponibiliza as instalações (recursos) para seus habitantes, enquanto os habitantes as utilizam em conjunto e atuam dentro da casa.

:::quiz{src="02-05-threads.quiz.json"}:::