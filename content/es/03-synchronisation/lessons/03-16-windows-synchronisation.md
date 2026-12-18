---
title: Mecanismos de sincronización de Windows
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
machine_translated: true
---
### Funciones de espera

Windows ofrece un concepto generalizado para la sincronización de hilos y procesos mediante las llamadas funciones de espera (wait functions). Estas funciones constituyen un mecanismo unificado para esperar a distintos objetos de sincronización. La idea básica de las funciones de espera es bloquear un hilo hasta que se produzca un suceso concreto o se alcance un tiempo de espera (timeout).

Las propiedades más importantes de las funciones de espera de Windows son:

- Comprueban si se dan unas condiciones especificadas.
- Si las condiciones no se cumplen, el hilo que llama queda bloqueado.
- Solo regresan cuando un objeto de sincronización indicado (o todos los objetos indicados) está en estado «señalizado» o se produce un timeout.
- Tras el regreso, normalmente se cambia el estado del objeto de sincronización (típicamente de vuelta a «no señalizado»).

Las funciones de espera más importantes en Windows son:

- `WaitForSingleObject`: Espera a un único objeto de sincronización.
- `WaitForMultipleObjects`: Permite esperar a varios objetos de sincronización a la vez.
- `SignalObjectAndWait`: Combina la señalización de un objeto con la espera a otro en una operación atómica.

Estas funciones pueden utilizarse con distintos objetos de sincronización como mutexes, semáforos, eventos e hilos. La implementación exacta de la funcionalidad de espera depende del objeto de sincronización concreto, lo que se asemeja al concepto de interfaces en los lenguajes de programación orientados a objetos.

### Ejemplos de funciones de espera

Para ilustrar el uso de las funciones de espera en Windows, veamos algunos ejemplos concretos:

**Semáforos**

En los semáforos, la función `WaitForSingleObject` equivale a la clásica operación P (o `wait`):

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

Esta función decrementa el contador del semáforo. Si el contador ya vale 0, el hilo que llama queda bloqueado hasta que el semáforo sea señalizado o expire el tiempo de espera indicado.

La operación V correspondiente (o `signal`) se implementa mediante la función `ReleaseSemaphore`:

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

Esta función incrementa el contador del semáforo y señaliza a los hilos en espera.

**Hilos**

En los objetos hilo, `WaitForSingleObject` se utiliza para esperar a que un hilo termine, de forma similar a la función `join` en otros sistemas:

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

Esta función bloquea el hilo que llama hasta que el hilo indicado haya terminado o expire el tiempo de espera.

**Mutexes**

Para los mutexes, `WaitForSingleObject` se utiliza para adquirir el mutex:

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

Si el mutex ya está ocupado, el hilo que llama queda bloqueado. La liberación del mutex se realiza mediante la función `ReleaseMutex`:

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Eventos**

Los eventos en Windows pueden restablecerse manualmente o automáticamente. `WaitForSingleObject` se utiliza para esperar a la señalización de un evento:

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

La señalización de un evento se realiza mediante la función `SetEvent`:

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::