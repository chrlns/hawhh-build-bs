---
title: Windows Synchronization Mechanisms
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
machine_translated: true
---
### Wait Functions

Windows offers a generalized concept for synchronizing threads and processes through so-called wait functions. These functions represent a uniform mechanism for waiting on various synchronization objects. The basic idea behind wait functions is to block a thread until a specific event occurs or a timeout is reached.

The most important properties of the Windows wait functions are:

- They check whether specified conditions are met.
- If the conditions are not fulfilled, the calling thread is blocked.
- They only return when a specified synchronization object (or all specified objects) is in the "signaled" state or a timeout occurs.
- After returning, the state of the synchronization object is usually changed (typically back to "not signaled").

The most important wait functions in Windows are:

- `WaitForSingleObject`: Waits for a single synchronization object.
- `WaitForMultipleObjects`: Enables waiting for multiple synchronization objects at the same time.
- `SignalObjectAndWait`: Combines signaling an object with waiting for another one in an atomic operation.

These functions can be used with various synchronization objects such as mutexes, semaphores, events, and threads. The exact implementation of the wait functionality depends on the respective synchronization object, which is similar to the concept of interfaces in object-oriented programming languages.

### Examples of Wait Functions

To illustrate the use of wait functions in Windows, let us look at some concrete examples:

**Semaphores**

For semaphores, the `WaitForSingleObject` function corresponds to the classic P operation (or `wait`):

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

This function decrements the semaphore counter. If the counter is already 0, the calling thread is blocked until the semaphore is signaled or the specified timeout expires.

The corresponding V operation (or `signal`) is implemented by the `ReleaseSemaphore` function:

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

This function increments the semaphore counter and signals waiting threads.

**Threads**

For thread objects, `WaitForSingleObject` is used to wait for the termination of a thread, similar to the `join` function in other systems:

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

This function blocks the calling thread until the specified thread has terminated or the timeout expires.

**Mutexes**

For mutexes, `WaitForSingleObject` is used to acquire the mutex:

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

If the mutex is already occupied, the calling thread is blocked. The mutex is released via the `ReleaseMutex` function:

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Events**

Events in Windows can be reset manually or automatically. `WaitForSingleObject` is used to wait for the signaling of an event:

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

The signaling of an event is done by the `SetEvent` function:

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::