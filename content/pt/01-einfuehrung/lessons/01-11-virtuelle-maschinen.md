---
title: Máquinas virtuais
chapter: 01-einfuehrung
lesson: 01-11-virtuelle-maschinen
order: 11
machine_translated: true
---
### Máquinas virtuais

As máquinas virtuais oferecem uma camada de abstração sobre o hardware físico e permitem a execução simultânea de vários sistemas operacionais em um host físico. Um hypervisor (ou Virtual Machine Monitor) gerencia a atribuição de recursos entre as diferentes máquinas virtuais.

Esta abordagem oferece vantagens consideráveis em relação ao isolamento e à utilização de recursos. Diferentes sistemas operacionais podem rodar lado a lado no mesmo hardware, sem se influenciarem mutuamente. Isso é especialmente útil em ambientes de servidor, onde permite uma consolidação eficiente de recursos.

Os desafios nas máquinas virtuais residem na sobrecarga (overhead) causada pela camada de abstração adicional e no gerenciamento complexo de recursos e no escalonamento (scheduling) pelo hypervisor. Dedicaremos o tema da virtualização ao [Capítulo 8: Virtualização](../../pages/08-virtualisierung/08-01-vorteile.html).

### Abordagens híbridas

Na prática, muitos sistemas operacionais modernos usam abordagens híbridas, que combinam características de diferentes estruturas. O kernel Linux, por exemplo, embora originalmente concebido como monolítico, assumiu com a introdução de módulos de kernel carregáveis algumas características de um sistema modular.

Windows NT e macOS (Darwin) são outros exemplos de kernels híbridos, que tentam explorar as vantagens de diferentes abordagens. Eles combinam um kernel pequeno com serviços adicionais que rodam parcialmente no modo kernel e parcialmente no modo usuário.

Essas abordagens híbridas buscam um compromisso entre desempenho, flexibilidade e manutenibilidade. Elas permitem usar as vantagens de diferentes estruturas e, ao mesmo tempo, minimizar suas respectivas desvantagens.

A escolha da estrutura do sistema operacional depende de vários fatores, incluindo a plataforma de destino, os requisitos de desempenho e a flexibilidade desejada. Cada abordagem tem seus pontos fortes e fracos específicos.

Um sistema operacional para um sistema de computador fixamente definido, por exemplo, um embedded design, talvez com poucos recursos, pode ser operado de forma mais razoável com um kernel monolítico fixamente definido do que com um microkernel flexível, mas mais complexo.

:::quiz{src="01-11-virtuelle-maschinen.quiz.json"}:::