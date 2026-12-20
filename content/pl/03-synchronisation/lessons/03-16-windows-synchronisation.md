---
title: Mechanizmy synchronizacji Windows
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
machine_translated: true
---
### Funkcje oczekiwania (Wait-Funktionen)

Windows oferuje uogólnioną koncepcję synchronizacji wątków i procesów za pomocą tzw. funkcji oczekiwania. Te funkcje stanowią jednolity mechanizm do oczekiwania na różne obiekty synchronizacji. Podstawowa idea funkcji oczekiwania polega na zablokowaniu wątku, aż wystąpi określone zdarzenie lub zostanie osiągnięty limit czasu.

Najważniejsze właściwości funkcji oczekiwania Windows to:

- Sprawdzają, czy określone warunki są spełnione.
- Jeśli warunki nie są spełnione, wywołujący wątek jest blokowany.
- Wracają dopiero, gdy określony obiekt synchronizacji (lub wszystkie określone obiekty) jest w stanie »sygnalizowanym« lub nastąpi limit czasu.
- Po powrocie stan obiektu synchronizacji jest zazwyczaj zmieniany (typowo z powrotem na »nie-sygnalizowany«).

Najważniejsze funkcje oczekiwania w Windows to:

- `WaitForSingleObject`: Czeka na jeden obiekt synchronizacji.
- `WaitForMultipleObjects`: Umożliwia oczekiwanie na kilka obiektów synchronizacji jednocześnie.
- `SignalObjectAndWait`: Łączy sygnalizowanie obiektu z oczekiwaniem na inny w jednej operacji atomowej.

Te funkcje można używać z różnymi obiektami synchronizacji, takimi jak mutexy, semafory, zdarzenia (events) i wątki. Dokładna implementacja funkcjonalności oczekiwania zależy od konkretnego obiektu synchronizacji, co przypomina koncepcję interfejsów w obiektowych językach programowania.

### Przykłady funkcji oczekiwania

Aby zilustrować użycie funkcji oczekiwania w Windows, rozważamy kilka konkretnych przykładów:

**Semafory**

Przy semaforach funkcja `WaitForSingleObject` odpowiada klasycznej operacji P (lub `wait`):

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

Ta funkcja dekrementuje licznik semafora. Jeśli licznik już wynosi 0, wywołujący wątek jest blokowany, aż semafor zostanie sygnalizowany lub upłynie podany limit czasu.

Odpowiednia operacja V (lub `signal`) jest implementowana przez funkcję `ReleaseSemaphore`:

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

Ta funkcja inkrementuje licznik semafora i sygnalizuje oczekujące wątki.

**Wątki**

Przy obiektach wątków `WaitForSingleObject` jest używane do oczekiwania na zakończenie wątku, podobnie jak funkcja `join` w innych systemach:

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

Ta funkcja blokuje wywołujący wątek, aż podany wątek zostanie zakończony lub upłynie limit czasu.

**Mutexy**

Dla mutexów `WaitForSingleObject` jest używane do przejęcia mutexa:

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

Jeśli mutex jest już zajęty, wywołujący wątek jest blokowany. Zwolnienie mutexa odbywa się przez funkcję `ReleaseMutex`:

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Zdarzenia (Events)**

Zdarzenia w Windows mogą być resetowane ręcznie lub automatycznie. `WaitForSingleObject` jest używane do oczekiwania na sygnalizowanie zdarzenia:

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

Sygnalizowanie zdarzenia odbywa się przez funkcję `SetEvent`:

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::
