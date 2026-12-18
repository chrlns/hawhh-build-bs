---
title: Shared memory
chapter: 03-synchronisation
lesson: 03-15-shared-memory
order: 15
machine_translated: true
---
### Shared memory

Shared memory is een efficiënt mechanisme voor inter-procescommunicatie in UNIX-systemen, dat meerdere processen in staat stelt toegang te krijgen tot een gedeeld geheugengebied. Dit staat een snelle gegevensoverdracht tussen processen toe, omdat er geen kopieeroperaties nodig zijn.

Het gebruik van shared memory in UNIX gebeurt typischerwijze in drie stappen:

1. Het aanleggen of opzoeken van een shared-memory-regio:

    ```
    shmid = shmget(key, size, flag)
    ```

2. Het inbinden in de adresruimte van een proces («shared memory attach»):

    ```
    virt_addr = shmat(shmid, &addr, flag)
    ```

3. Toegang tot het gedeelde geheugengebied door normale geheugenoperaties

Bij het gebruik van shared memory is het belangrijk om in de gaten te houden dat de synchronisatie van de toegang tot het gedeelde geheugengebied in de verantwoordelijkheid van de programmeur ligt. Hiervoor moeten extra synchronisatiemechanismen zoals semaphores of mutexen gebruikt worden om race conditions of gegevenscorruptie te vermijden.

### Message queues

Message queues bieden in UNIX-systemen een gestructureerde aanpak voor de asynchrone inter-procescommunicatie. Ze stellen processen in staat berichten in een wachtrij achter te leggen en daaruit te ontvangen.

Het gebruik van message queues in UNIX gebeurt typischerwijze in de volgende stappen:

1. Het aanmaken of krijgen van een message queue:

    ```
    msgqid = msgget(key, flag)
    ```

2. Het verzenden van een bericht:

    ```
    msgsnd(msgqid, &msg, length, flag)
    ```

3. Het ontvangen van een bericht:

    ```
    msgrcv(msgqid, &msg, maxlength, type, flag)
    ```

Bij de `msgrcv`-operatie kan de ontvanger zoeken naar berichten van een bepaald type. Indien geen passend bericht gevonden wordt, kan de ontvanger afhankelijk van de gezette flag blokkeren of een foutmelding ontvangen.

Message queues bieden een flexibele mogelijkheid voor inter-procescommunicatie, in het bijzonder wanneer asynchrone, getypeerde communicatie vereist is. Er zijn nog andere bussystemen die eerder op hoger applicatieniveau te vinden zijn, bijvoorbeeld *dbus*.

### Sockets

Sockets vertegenwoordigen in UNIX-systemen een veelzijdige interface voor de netwerkcommunicatie. Ze maken zowel de lokale als de netwerkbrede communicatie tussen processen mogelijk.

Het gebruik van sockets volgt typischerwijze het client-server-model:

- Server maakt een socket aan, bindt hem aan een adres en een bepaald poortnummer en wacht op inkomende verbindingen.
- Clients maken een socket aan en verbinden zich met het adres (plus poort) van de server.
- Na een geslaagde verbinding kunnen beide kanten gegevens verzenden en ontvangen.

In Java wordt de socket-programmatie ondersteund door de klassen in het `java.net`-pakket.

Sockets bieden een flexibele en krachtige mogelijkheid voor inter-procescommunicatie, in het bijzonder voor verdeelde systemen en netwerktoepassingen. Ze zijn een fundamenteel bestanddeel van moderne besturingssystemen en vormen de grondslag voor veel hooglagige netwerpprotocollen en -diensten.

:::quiz{src="03-15-shared-memory.quiz.json"}:::