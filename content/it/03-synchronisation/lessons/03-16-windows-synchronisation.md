---
title: Meccanismi di sincronizzazione di Windows
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
machine_translated: true
---
### Funzioni di attesa

Windows offre un concetto generalizzato per la sincronizzazione di thread e processi tramite le cosiddette funzioni di attesa (wait). Queste funzioni rappresentano un meccanismo unificato per attendere su diversi oggetti di sincronizzazione. L'idea di base delle funzioni di attesa è quella di bloccare un thread finché non si verifica un determinato evento o non viene raggiunto un timeout.

Le caratteristiche più importanti delle funzioni di attesa di Windows sono:

- Verificano se sono soddisfatte condizioni specifiche.
- Se le condizioni non sono soddisfatte, il thread che ha effettuato la chiamata viene bloccato.
- Restituiscono il controllo solo quando un oggetto di sincronizzazione indicato (o tutti gli oggetti indicati) si trova nello stato «segnalato» o quando si verifica un timeout.
- Dopo il ritorno, di norma lo stato dell'oggetto di sincronizzazione viene modificato (tipicamente riportato a «non segnalato»).

Le funzioni di attesa più importanti in Windows sono:

- `WaitForSingleObject`: attende su un singolo oggetto di sincronizzazione.
- `WaitForMultipleObjects`: consente di attendere contemporaneamente su più oggetti di sincronizzazione.
- `SignalObjectAndWait`: combina la segnalazione di un oggetto con l'attesa su un altro in un'unica operazione atomica.

Queste funzioni possono essere utilizzate con diversi oggetti di sincronizzazione come mutex, semafori, eventi e thread. L'implementazione esatta della funzionalità di attesa dipende dal singolo oggetto di sincronizzazione, il che richiama il concetto di interfacce nei linguaggi di programmazione orientati agli oggetti.

### Esempi di funzioni di attesa

Per illustrare l'uso delle funzioni di attesa in Windows, esaminiamo alcuni esempi concreti:

**Semafori**

Per i semafori, la funzione `WaitForSingleObject` corrisponde alla classica operazione P (o `wait`):

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

Questa funzione decrementa il contatore del semaforo. Se il contatore è già 0, il thread che ha effettuato la chiamata viene bloccato finché il semaforo non viene segnalato o fino alla scadenza del timeout indicato.

La corrispondente operazione V (o `signal`) è implementata dalla funzione `ReleaseSemaphore`:

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

Questa funzione incrementa il contatore del semaforo e segnala i thread in attesa.

**Thread**

Per gli oggetti thread, `WaitForSingleObject` viene utilizzata per attendere il termine di un thread, in modo simile alla funzione `join` in altri sistemi:

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

Questa funzione blocca il thread che ha effettuato la chiamata finché il thread indicato non è terminato o fino alla scadenza del timeout.

**Mutex**

Per i mutex, `WaitForSingleObject` viene utilizzata per acquisire il mutex:

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

Se il mutex è già occupato, il thread che ha effettuato la chiamata viene bloccato. Il rilascio del mutex avviene tramite la funzione `ReleaseMutex`:

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Eventi**

Gli eventi in Windows possono essere ripristinati manualmente o automaticamente. `WaitForSingleObject` viene utilizzata per attendere la segnalazione di un evento:

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

La segnalazione di un evento avviene tramite la funzione `SetEvent`:

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::