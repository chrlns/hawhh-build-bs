---
title: Windows-Synchronisationsmechanismen
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
---
### Wait-Funktionen

Windows bietet ein verallgemeinertes Konzept für die Synchronisation von Threads und Prozessen durch sogenannte Wait-Funktionen. Diese Funktionen stellen einen einheitlichen Mechanismus dar, um auf verschiedene Synchronisationsobjekte zu warten. Die grundlegende Idee hinter den Wait-Funktionen ist es, einen Thread zu blockieren, bis ein bestimmtes Ereignis eintritt oder ein Timeout erreicht wird.

Die wichtigsten Eigenschaften der Windows Wait-Funktionen sind:

- Sie prüfen, ob spezifizierte Bedingungen vorliegen.
- Wenn die Bedingungen nicht erfüllt sind, wird der aufrufende Thread blockiert.
- Sie kehren erst zurück, wenn ein angegebenes Synchronisationsobjekt (oder alle angegebenen Objekte) im Zustand „signalisiert“ ist oder ein Timeout eintritt.
- Nach der Rückkehr wird in der Regel der Zustand des Synchronisationsobjekts verändert (typischerweise zurück zu „nicht-signalisiert“).

Die wichtigsten Wait-Funktionen in Windows sind:

- `WaitForSingleObject`: Wartet auf ein einzelnes Synchronisationsobjekt.
- `WaitForMultipleObjects`: Ermöglicht das Warten auf mehrere Synchronisationsobjekte gleichzeitig.
- `SignalObjectAndWait`: Kombiniert das Signalisieren eines Objekts mit dem Warten auf ein anderes in einer atomaren Operation.

Diese Funktionen können mit verschiedenen Synchronisationsobjekten wie Mutexen, Semaphoren, Events und Threads verwendet werden. Die genaue Implementierung der Wait-Funktionalität hängt vom jeweiligen Synchronisationsobjekt ab, was dem Konzept von Interfaces in objektorientierten Programmiersprachen ähnelt.

### Beispiele für Wait-Funktionen

Um die Verwendung von Wait-Funktionen in Windows zu veranschaulichen, betrachten wir einige konkrete Beispiele:

**Semaphore**

Bei Semaphoren entspricht die `WaitForSingleObject`-Funktion der klassischen P-Operation (oder `wait`):

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

Diese Funktion dekrementiert den Semaphor-Zähler. Wenn der Zähler bereits 0 ist, wird der aufrufende Thread blockiert, bis der Semaphor signalisiert wird oder der angegebene Timeout abläuft.

Die entsprechende V-Operation (oder `signal`) wird durch die `ReleaseSemaphore`-Funktion implementiert:

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

Diese Funktion inkrementiert den Semaphor-Zähler und signalisiert wartende Threads.

**Threads**

Bei Thread-Objekten wird `WaitForSingleObject` verwendet, um auf die Beendigung eines Threads zu warten, ähnlich der `join`-Funktion in anderen Systemen:

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

Diese Funktion blockiert den aufrufenden Thread, bis der angegebene Thread beendet ist oder der Timeout abläuft.

**Mutexe**

Für Mutexe wird `WaitForSingleObject` verwendet, um den Mutex zu erwerben:

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

Wenn der Mutex bereits besetzt ist, wird der aufrufende Thread blockiert. Die Freigabe des Mutex erfolgt durch die `ReleaseMutex`-Funktion:

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Events**

Events in Windows können manuell oder automatisch zurückgesetzt werden. `WaitForSingleObject` wird verwendet, um auf die Signalisierung eines Events zu warten:

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

Die Signalisierung eines Events erfolgt durch die `SetEvent`-Funktion:

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::
