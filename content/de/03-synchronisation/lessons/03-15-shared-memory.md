---
title: Shared Memory
chapter: 03-synchronisation
lesson: 03-15-shared-memory
order: 15
---
### Shared Memory

Shared Memory ist ein effizienter Mechanismus zur Interprozesskommunikation in UNIX-Systemen, der es mehreren Prozessen ermöglicht, auf einen gemeinsamen Speicherbereich zuzugreifen. Dies erlaubt eine schnelle Datenübertragung zwischen Prozessen, da keine Kopieroperationen erforderlich sind.

Die Verwendung von Shared Memory in UNIX erfolgt typischerweise in drei Schritten:

1. Anlegen oder Suchen einer Shared Memory Region:

    ```
    shmid = shmget(key, size, flag)
    ```

2. Einbinden in den Adressraum eines Prozesses („Shared Memory Attach“):

    ```
    virt_addr = shmat(shmid, &addr, flag)
    ```

3. Zugriff auf den gemeinsamen Speicherbereich durch normale Speicheroperationen

Bei der Verwendung von Shared Memory ist es wichtig zu beachten, dass die Synchronisation des Zugriffs auf den gemeinsamen Speicherbereich in der Verantwortung des Programmierers liegt. Hierfür müssen zusätzliche Synchronisationsmechanismen wie Semaphore oder Mutexe verwendet werden, um Race Conditions oder Datenkorruption zu vermeiden.

### Message Queues

Message Queues bieten in UNIX-Systemen einen strukturierten Ansatz für die asynchrone Interprozesskommunikation. Sie ermöglichen es Prozessen, Nachrichten in einer Queue zu hinterlegen und aus dieser zu empfangen.

Die Verwendung von Message Queues in UNIX erfolgt typischerweise in folgenden Schritten:

1. Erzeugen oder Zugriff auf eine Message Queue:

    ```
    msgqid = msgget(key, flag)
    ```

2. Senden einer Nachricht:

    ```
    msgsnd(msgqid, &msg, length, flag)
    ```

3. Empfangen einer Nachricht:

    ```
    msgrcv(msgqid, &msg, maxlength, type, flag)
    ```

Bei der `msgrcv`-Operation kann der Empfänger nach Nachrichten eines bestimmten Typs suchen. Wenn keine passende Nachricht gefunden wird, kann der Empfänger je nach gesetztem Flag blockieren oder eine Fehlermeldung erhalten.

Message Queues bieten eine flexible Möglichkeit zur Interprozesskommunikation, insbesondere wenn eine asynchrone, typisierte Kommunikation erforderlich ist. Es gibt noch andere Bussysteme, die eher auf höherer Anwendungsebene zu finden sind, z. B. *dbus*.

### Sockets

Sockets stellen in UNIX-Systemen eine vielseitige Schnittstelle für die Netzwerkkommunikation dar. Sie ermöglichen sowohl die lokale als auch die netzwerkweite Kommunikation zwischen Prozessen.

Die Verwendung von Sockets folgt typischerweise dem Client-Server-Modell:

- Server erstellt einen Socket, bindet ihn an eine Adresse und eine bestimmte Portnummer und wartet auf eingehende Verbindungen.
- Clients erstellen einen Socket und verbinden sich mit der Adresse (plus Port) des Servers.
- Nach erfolgreicher Verbindung können beide Seiten Daten senden und empfangen.

In Java wird die Socket-Programmierung durch die Klassen im `java.net`-Paket unterstützt.

Sockets bieten eine flexible und leistungsfähige Möglichkeit zur Interprozesskommunikation, insbesondere für verteilte Systeme und Netzwerkanwendungen. Sie sind ein fundamentaler Bestandteil moderner Betriebssysteme und bilden die Grundlage für viele höherschichtige Netzwerkprotokolle und -dienste.

:::quiz{src="03-15-shared-memory.quiz.json"}:::
