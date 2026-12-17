---
title: Mécanismes de synchronisation Windows
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
machine_translated: true
---
### Fonctions d'attente

Windows offre un concept généralisé de synchronisation des threads et des processus au moyen de ce que l'on appelle des fonctions d'attente (Wait-Funktionen). Ces fonctions représentent un mécanisme unifié pour attendre différents objets de synchronisation. L'idée de base des fonctions d'attente est de bloquer un thread jusqu'à ce qu'un événement déterminé se produise ou qu'un timeout soit atteint.

Les propriétés les plus importantes des fonctions d'attente Windows sont :

- Elles vérifient si des conditions spécifiques sont réunies.
- Si les conditions ne sont pas remplies, le thread appelant est bloqué.
- Elles ne reviennent que lorsqu'un objet de synchronisation indiqué (ou tous les objets indiqués) est à l'état 'signalisé' ou qu'un timeout se produit.
- Après le retour, l'état de l'objet de synchronisation est généralement modifié (typiquement de retour à 'non signalisé').

Les fonctions d'attente les plus importantes dans Windows sont :

- `WaitForSingleObject` : attend un objet de synchronisation unique.
- `WaitForMultipleObjects` : permet d'attendre plusieurs objets de synchronisation simultanément.
- `SignalObjectAndWait` : combine la signalisation d'un objet et l'attente d'un autre en une seule opération atomique.

Ces fonctions peuvent être utilisées avec différents objets de synchronisation tels que des mutex, des sémaphores, des événements et des threads. L'implémentation exacte de la fonctionnalité d'attente dépend de l'objet de synchronisation respectif, ce qui ressemble au concept des interfaces dans les langages de programmation orientés objet.

### Exemples de fonctions d'attente

Pour illustrer l'utilisation des fonctions d'attente dans Windows, examinons quelques exemples concrets :

**Sémaphores**

Pour les sémaphores, la fonction `WaitForSingleObject` correspond à l'opération P classique (ou `wait`) :

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

Cette fonction décrémente le compteur de sémaphore. Si le compteur vaut déjà 0, le thread appelant est bloqué jusqu'à ce que le sémaphore soit signalisé ou que le timeout indiqué expire.

L'opération V correspondante (ou `signal`) est implémentée par la fonction `ReleaseSemaphore` :

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

Cette fonction incrémente le compteur de sémaphore et signalise les threads en attente.

**Threads**

Pour les objets thread, `WaitForSingleObject` est utilisé pour attendre la terminaison d'un thread, de manière similaire à la fonction `join` dans d'autres systèmes :

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

Cette fonction bloque le thread appelant jusqu'à ce que le thread indiqué soit terminé ou que le timeout expire.

**Mutex**

Pour les mutex, `WaitForSingleObject` est utilisé pour acquérir le mutex :

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

Si le mutex est déjà occupé, le thread appelant est bloqué. La libération du mutex s'effectue par la fonction `ReleaseMutex` :

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Événements**

Les événements dans Windows peuvent être réinitialisés manuellement ou automatiquement. `WaitForSingleObject` est utilisé pour attendre la signalisation d'un événement :

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

La signalisation d'un événement s'effectue par la fonction `SetEvent` :

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::
