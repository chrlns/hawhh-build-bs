---
title: Windows-synchronisatiemechanismen
chapter: 03-synchronisation
lesson: 03-16-windows-synchronisation
order: 16
machine_translated: true
---
### Wait-functies

Windows biedt een veralgemeend concept voor de synchronisatie van threads en processen via zogenoemde wait-functies. Deze functies vertegenwoordigen een uniform mechanisme om op verschillende synchronisatieobjecten te wachten. Het basisidee achter de wait-functies is het blokkeren van een thread tot een bepaald gebeurtenis optreedt of een timeout bereikt wordt.

De belangrijkste eigenschappen van de Windows wait-functies zijn:

- Ze controleren of gespecificeerde voorwaarden aanwezig zijn.
- Indien de voorwaarden niet vervuld zijn, wordt de aanroepende thread geblokkeerd.
- Ze keren pas terug wanneer een opgegeven synchronisatieobject (of alle opgegeven objecten) in de toestand «gesignaaliseerd» is of een timeout optreedt.
- Na het terugkeren wordt doorgaans de toestand van het synchronisatieobject gewijzigd (typischerwijze terug naar «niet-gesignaaliseerd»).

De belangrijkste wait-functies in Windows zijn:

- `WaitForSingleObject`: wacht op één enkel synchronisatieobject.
- `WaitForMultipleObjects`: maakt het wachten op meerdere synchronisatieobjecten gelijktijdig mogelijk.
- `SignalObjectAndWait`: combineert het signaleren van een object met het wachten op een ander in een atomaire operatie.

Deze functies kunnen worden gebruikt met verschillende synchronisatieobjecten zoals mutexen, semaphores, events en threads. De precieze implementatie van de wait-functionaliteit hangt af van het respectieve synchronisatieobject, wat het concept van interfaces in objectgeoriënteerde programmeertalen benadert.

### Voorbeelden van wait-functies

Om het gebruik van wait-functies in Windows te verduidelijken, beschouwen we enkele concrete voorbeelden:

**Semaphores**

Bij semaphores komt de `WaitForSingleObject`-functie overeen met de klassieke P-operatie (of `wait`):

```c
DWORD WaitForSingleObject(HANDLE hSemaphore, DWORD dwMilliseconds);
```

Deze functie vermindert de semaphore-teller. Indien de teller reeds 0 is, wordt de aanroepende thread geblokkeerd tot de semaphore gesignaaliseerd wordt of de opgegeven timeout verstrijkt.

De overeenkomstige V-operatie (of `signal`) wordt geïmplementeerd door de `ReleaseSemaphore`-functie:

```c
BOOL ReleaseSemaphore(HANDLE hSemaphore, LONG lReleaseCount, LPLONG lpPreviousCount);
```

Deze functie verhoogt de semaphore-teller en signaleert wachtende threads.

**Threads**

Bij thread-objecten wordt `WaitForSingleObject` gebruikt om op de beëindiging van een thread te wachten, vergelijkbaar met de `join`-functie in andere systemen:

```c
DWORD WaitForSingleObject(HANDLE hThread, DWORD dwMilliseconds);
```

Deze functie blokkeert de aanroepende thread tot de opgegeven thread beëindigd is of de timeout verstrijkt.

**Mutexen**

Voor mutexen wordt `WaitForSingleObject` gebruikt om de mutex te verwerven:

```c
DWORD WaitForSingleObject(HANDLE hMutex, DWORD dwMilliseconds);
```

Indien de mutex reeds bezet is, wordt de aanroepende thread geblokkeerd. De vrijgifte van de mutex gebeurt door de `ReleaseMutex`-functie:

```c
BOOL ReleaseMutex(HANDLE hMutex);
```

**Events**

Events in Windows kunnen handmatig of automatisch worden teruggezet. `WaitForSingleObject` wordt gebruikt om op de signalisering van een event te wachten:

```c
DWORD WaitForSingleObject(HANDLE hEvent, DWORD dwMilliseconds);
```

De signalisering van een event gebeurt door de `SetEvent`-functie:

```c
BOOL SetEvent(HANDLE hEvent);
```

:::quiz{src="03-16-windows-synchronisation.quiz.json"}:::