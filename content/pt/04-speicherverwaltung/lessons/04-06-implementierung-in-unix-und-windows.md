---
title: Implementação em Unix e Windows
chapter: 04-speicherverwaltung
lesson: 04-06-implementierung-in-unix-und-windows
order: 6
machine_translated: true
---
### Implementação em Unix e Windows

A implementação da memória virtual varia entre os diferentes sistemas operacionais; aqui, como exemplo, as diferenças entre Unix e Windows, que seguem abordagens diferentes.

Em sistemas baseados em Unix:

- Uso de uma estratégia global de substituição
- Emprego de um «page daemon», que verifica periodicamente o estado da memória e, quando necessário, descarrega páginas
- Uso de um algoritmo do relógio modificado para a substituição de páginas
- Implementação de um processo «swapper», que carrega e descarrega processos inteiros para regular a pressão de memória

No Windows:

- Uso de uma estratégia local de substituição baseada no modelo de *working set*
- Cada processo tem um working set mínimo e um máximo
- Emprego de um «balance set manager», que verifica periodicamente o estado do sistema
- Implementação de um «working set manager», que ajusta o tamanho dos working sets dos processos
- Combinação das estratégias de working set e de page fault frequency para uma atribuição adaptativa de memória

:::quiz{src="04-06-implementierung-in-unix-und-windows.quiz.json"}:::