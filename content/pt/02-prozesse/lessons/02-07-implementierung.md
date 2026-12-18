---
title: Implementação de processos e threads
chapter: 02-prozesse
lesson: 02-07-implementierung
order: 7
machine_translated: true
---
### Implementação em Unix/Linux

Em sistemas Unix/Linux, a implementação de processos e threads baseia-se em um conceito unificado, que é denominado «task». Cada task, seja um processo ou uma thread, é identificado por um ID de task único. Essa arquitetura permite que o kernel trate processos e threads de forma praticamente igual, o que certamente é eficiente.

A criação de processos em Unix/Linux é feita tradicionalmente pela chamada de sistema `fork()`. Essa chamada cria uma cópia exata do processo que a chamou, sendo que o novo processo é denominado processo filho. A chamada `fork()` retorna duas vezes: uma vez no processo pai e uma vez no novo processo filho criado. Para executar código diferente no processo pai e no processo filho, o valor de retorno de `fork()` é verificado: se ele for 0, estamos no processo filho.

Para a implementação de threads, o Linux oferece uma variante especial do comando `fork()`: `clone()`[^fn1]. A chamada de sistema `clone()` oferece a possibilidade de definir com precisão, por parâmetros, a parcela do contexto de processo e do espaço de endereços compartilhados. Isso permite um controle granular sobre quais recursos devem ser compartilhados entre o processo pai e a task recém-criada.

As primeiras implementações de fork eram ineficientes, porque de fato a memória do processo pai era copiada. Isso não é mais feito hoje, pois graças à memória virtual é possível compartilhar a memória com o processo pai até que ocorra um acesso de escrita (copy on write). Se a uma chamada fork seguir uma chamada de sistema exec, essa cópia desnecessária é eliminada. Atualmente, também existe na API POSIX uma chamada de sistema posix_spawn, que simplifica a criação de um processo completamente novo.

### Implementação no Windows

Em contraste com Unix/Linux, o Windows segue uma abordagem diferente na implementação de processos e threads. O Windows oferece um suporte completo e nativo a threads, que são consideradas as unidades básicas de execução. Os processos no Windows servem primariamente como contêineres de recursos, enquanto as threads representam as verdadeiras unidades executáveis.

A criação de processos no Windows é feita pela chamada de sistema `CreateProcess()`. Essa chamada é mais abrangente do que o `fork()` unixense e combina as funcionalidades de `fork()` e `exec()` em uma única chamada. `CreateProcess()` cria um novo processo e carrega simultaneamente o código de programa no espaço de endereços do novo processo. A chamada retorna um «handle» para o novo processo, que serve como referência de objeto para operações posteriores.

As threads são criadas no Windows pela chamada de API `CreateThread()`. Cada thread no Windows é uma thread de nível de kernel (kernel-level thread), o que significa que o escalonamento (scheduling) é realizado diretamente pelo kernel do sistema operacional. O Windows oferece uma série de funções de API para o gerenciamento de threads, incluindo `GetCurrentThread()`, `SuspendThread()`, `ResumeThread()`, `Sleep()` e `CloseHandle()`.

Uma diferença importante em relação a Unix/Linux é que o Windows não mantém uma relação automática pai-filho entre processos após a criação. Em vez disso, o Windows oferece a possibilidade de agrupar processos por meio dos chamados objetos de trabalho (job objects, chamada de sistema `CreateJobObject()`), o que permite o gerenciamento conjunto de processos.

[^fn1]: https://man7.org/linux/man-pages/man2/clone.2.html

:::quiz{src="02-07-implementierung.quiz.json"}:::