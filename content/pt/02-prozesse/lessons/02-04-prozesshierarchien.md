---
title: Hierarquias de processos
chapter: 02-prozesse
lesson: 02-04-prozesshierarchien
order: 4
machine_translated: true
---
### Hierarquias de processos

Em sistemas Unix, os processos formam uma estrutura hierárquica. Cada processo tem um ID de processo (PID) único e é, com exceção do processo init (PID 1 ou 0), filho de outro processo. Essa relação pai-filho permanece durante toda a duração de vida dos processos. A hierarquia de processos em Unix começa com o processo init, que é iniciado como primeiro processo durante a inicialização (boot) do sistema. Todos os outros processos são descendentes diretos ou indiretos desse processo init. Essa hierarquia permite um gerenciamento estruturado de processos e apoia conceitos como grupos de processos.

Mas o que acontece com os processos filhos quando um processo pai é encerrado? Isso não é um problema: quando um processo pai é encerrado, seus processos filhos são em regra realocados ao processo init.

### Encerramento de processos

O encerramento de um processo, também chamado de término de processo, pode ocorrer por vários motivos. Em princípio, distingue-se entre encerramento voluntário e involuntário. Um encerramento voluntário ocorre quando um processo concluiu sua tarefa com êxito ou quando ele próprio detectou um erro e, em seguida, se encerra. O encerramento involuntário pode ser provocado pelo sistema operacional devido a erros graves (por exemplo, violações de acesso à memória) ou por outros processos por meio de chamadas de sistema especiais (como `kill`[^fn1] no UNIX ou `TerminateProcess`[^fn2] no Windows). No encerramento de um processo, todos os recursos ocupados pelo processo são liberados, incluindo a memória principal, arquivos abertos e buffers de I/O. O sistema operacional garante que todos os processos filhos do processo encerrado sejam ou terminados ou realocados a outro processo (tipicamente ao processo init), para evitar processos órfãos.


[^fn1]: https://man7.org/linux/man-pages/man2/kill.2.html
[^fn2]: https://learn.microsoft.com/de-de/windows/win32/api/processthreadsapi/nf-processthreadsapi-terminateprocess

:::quiz{src="02-04-prozesshierarchien.quiz.json"}:::