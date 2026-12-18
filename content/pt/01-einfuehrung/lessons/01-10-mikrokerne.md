---
title: Microkernels
chapter: 01-einfuehrung
lesson: 01-10-mikrokerne
order: 10
machine_translated: true
---
### Microkernels

Como reação às desvantagens dos sistemas monolíticos, desenvolveu-se a abordagem de microkernel. Nesta estrutura, o kernel contém apenas as funções minimamente necessárias, enquanto a maior parte dos serviços do sistema operacional é transferida para o modo usuário.

O microkernel é tipicamente encarregado de tarefas básicas como a gestão de processos, comunicação simples entre processos e gerenciamento de memória básico. Outros serviços, como sistemas de arquivos, drivers de dispositivo e protocolos de rede, rodam como processos separados no modo usuário (ou em um modo com permissões reduzidas, por exemplo Ring 1/2 na arquitetura x86).

Esta estrutura modular oferece várias vantagens. Ela melhora a estabilidade do sistema, já que um erro em um serviço não compromete necessariamente todo o sistema. Por exemplo, um serviço que travou pode ser simplesmente reiniciado pelo kernel. Os serviços rodam separados; o acesso de um serviço a outro só é possível por meio de interfaces definidas. Além disso, a estrutura modular facilita a expansibilidade e a manutenibilidade do sistema, já que os componentes podem ser substituídos ou atualizados mais facilmente.

O preço dessa flexibilidade é, no entanto, frequentemente um desempenho menor em comparação com o kernel monolítico, devido à sobrecarga (overhead) causada por trocas de contexto frequentes (ou seja, a alternância entre programas em execução) e comunicação entre processos (comunicação entre programas em execução). A troca entre diferentes níveis de permissão, por exemplo entre Ring 0 e Ring 3, era desfavorável do ponto de vista de desempenho nas antigas arquiteturas de processadores, já que em muitos casos os caches precisavam ser invalidados nessas trocas, para que dados de um nível de permissão não fossem acidentalmente visíveis em outro. Isso hoje, em geral, não é mais necessário graças à marcação (tagging) das cache lines (ARM 2009).

Exemplos conhecidos de sistemas de microkernel são MINIX[^fn1] e GNU Hurd[^fn2].

### Modelo cliente-servidor

O modelo cliente-servidor amplia o conceito de microkernel e é especialmente adequado para sistemas distribuídos e grandes computadores em cluster. Nesta estrutura, o sistema baseia-se em um microkernel, mas os serviços podem ser fornecidos pela rede.

Esta arquitetura permite alta escalabilidade e flexibilidade, já que os serviços podem ser adicionados ou removidos dinamicamente e até mesmo distribuídos por várias máquinas físicas. Ela é especialmente adequada para aplicações em ambientes distribuídos e cenários de computação em nuvem.

Os desafios neste modelo residem na complexidade da comunicação e da sincronização entre os componentes distribuídos, bem como nas definitivamente maiores latências na comunicação de rede.


[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/

:::quiz{src="01-10-mikrokerne.quiz.json"}:::