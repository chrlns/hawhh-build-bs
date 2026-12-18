---
title: Estratégias contra deadlocks
chapter: 03-synchronisation
lesson: 03-18-strategien-gegen-deadlocks
order: 18
machine_translated: true
---
### Estratégias contra deadlocks

Existem quatro estratégias principais no tratamento de deadlocks.

#### Impedimento de deadlock (deadlock prevention)

Esta estratégia visa tornar estruturalmente impossível pelo menos uma das quatro condições necessárias para deadlocks:

- **Eliminação da exclusão mútua:** isso muitas vezes não é possível, pois muitos recursos exigem acesso exclusivo.
- **Impedimento do «hold and wait»:** os processos devem solicitar todos os recursos necessários de uma só vez. Isso pode levar a um uso ineficiente dos recursos.
- **Introdução de preempção:** os recursos podem ser tomados à força dos processos. Isso não é viável para muitos tipos de recursos.
- **Evitação da espera circular:** os recursos são solicitados em uma ordem fixa. Isso pode restringir a flexibilidade do sistema, mas muitas vezes é a única opção viável na programação.

#### Evitação de deadlock (deadlock avoidance)

Nesta estratégia, o sistema é monitorado continuamente para garantir que ele nunca entre em um estado inseguro que possa levar a um deadlock. Um algoritmo conhecido para isso é o algoritmo do banqueiro de Dijkstra:

- O algoritmo verifica, a cada solicitação de recurso, se a atribuição levaria a um estado inseguro.
- Um estado é considerado seguro se houver uma ordem na qual todos os processos possam atender às suas solicitações máximas de recursos e terminar.
- Os recursos só são atribuídos se o estado resultante for seguro.

O algoritmo do banqueiro, porém, exige conhecimento prévio das solicitações máximas de recursos de todos os processos, o que na prática muitas vezes não está disponível.

#### Detecção e recuperação de deadlocks

Esta estratégia permite a ocorrência de deadlocks, mas tenta detectá-los e resolvê-los:

- **Detecção:** o sistema é analisado periodicamente ou quando há suspeita de um deadlock, frequentemente com a ajuda de grafos de alocação de recursos ou variantes do algoritmo do banqueiro.
- **Recuperação:** após a detecção de um deadlock, várias medidas podem ser adotadas:
  - Aborto de um ou mais processos envolvidos
  - Remoção forçada de recursos
  - Rollback de processos para um estado anterior seguro

#### Heurísticas de sistemas operacionais

Na prática, muitos sistemas operacionais usam abordagens heurísticas para evitar deadlocks ou minimizar seus efeitos:

- Limitação temporal de ocupações de recursos
- Priorização de processos
- Uso de gerenciadores de recursos (por exemplo, spooling para impressoras)
- Verificação regular e encerramento de processos bloqueados por muito tempo

Essas heurísticas não oferecem garantia contra deadlocks, mas podem ser eficazes em muitos cenários práticos.

Em resumo, a escolha da estratégia contra deadlocks depende dos requisitos e características específicos do sistema. Enquanto o impedimento e a evitação de deadlocks podem ser preferidos em sistemas críticos de segurança, em muitas aplicações gerais as abordagens heurísticas são frequentemente mais viáveis devido à sua flexibilidade e menor overhead.

:::quiz{src="03-18-strategien-gegen-deadlocks.quiz.json"}:::