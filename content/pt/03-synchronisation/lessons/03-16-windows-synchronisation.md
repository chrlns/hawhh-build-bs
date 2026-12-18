---
title: Mecanismos de sincronização do Windows
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
machine_translated: true
---
### Funções de espera (wait)

O Windows oferece um conceito generalizado de sincronização de threads e processos por meio das chamadas funções de espera (wait). Essas funções representam um mecanismo unificado para aguardar diferentes objetos de sincronização. A ideia básica por trás das funções de espera é bloquear um thread até que um evento específico ocorra ou que um tempo limite (timeout) seja atingido.

As propriedades mais importantes das funções de espera do Windows são:

- Elas verificam se condições específicas estão presentes.
- Se as condições não estiverem satisfeitas, o thread que as chamou é bloqueado.
- Elas só retornam quando um objeto de sincronização indicado (ou todos os objetos indicados) estiver no estado «sinalizado» ou quando ocorrer um timeout.
- Após o retorno, em geral o estado do objeto de sincronização é alterado (tipicamente de volta para «não sinalizado»).

As funções de espera mais importantes no Windows são:

- `WaitForSingleObject`: aguarda um único objeto de sincronização.
- `WaitForMultipleObjects`: permite aguardar vários objetos de sincronização simultaneamente.
- `SignalObjectAndWait`: combina o sinalizar de um objeto com a espera por outro em uma operação atômica.

Essas funções podem ser usadas com vários objetos de sincronização, como mutexes, semáforos, eventos (events) e threads. A implementação exata da funcionalidade de espera depende do objeto de sincronização respectivo, o que se assemelha ao conceito de interfaces em linguagens de programação orientadas a objetos.

### Exemplos de funções de espera

Para ilustrar o uso das funções de espera no Windows, vamos considerar alguns exemplos concretos:

**Semáforos**

Nos semáforos, a função `WaitForSingleObject` corresponde à operação P clássica (ou `wait`):

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

Essa função decrementa o contador do semáforo. Se o contador já for 0, o thread que a chamou é bloqueado até que o semáforo seja sinalizado ou que o tempo limite indicado expire.

A operação V correspondente (ou `signal`) é implementada pela função `ReleaseSemaphore`:

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

Essa função incrementa o contador do semáforo e sinaliza os threads em espera.

**Threads**

Em objetos thread, `WaitForSingleObject` é usado para aguardar a finalização de um thread, de forma semelhante à função `join` em outros sistemas:

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

Essa função bloqueia o thread que a chamou até que o thread indicado seja finalizado ou que o timeout expire.

**Mutexes**

Para mutexes, `WaitForSingleObject` é usado para adquirir o mutex:

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

Se o mutex já estiver ocupado, o thread que o chamou é bloqueado. A liberação do mutex é feita pela função `ReleaseMutex`:

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Events**

Os eventos (events) no Windows podem ser redefinidos manualmente ou automaticamente. `WaitForSingleObject` é usado para aguardar a sinalização de um evento:

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

A sinalização de um evento é feita pela função `SetEvent`:

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::