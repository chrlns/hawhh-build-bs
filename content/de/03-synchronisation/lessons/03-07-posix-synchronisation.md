---
title: POSIX-Synchronisationsmechanismen
chapter: 03-synchronisation
lesson: 03-07-posix-synchronisation
order: 7
---
### Signale

Signale sind ein Mechanismus in UNIX-Systemen zur Interprozesskommunikation und Prozesssteuerung. Sie ermöglichen es, Prozesse über eingetretene Ereignisse zu informieren und darauf zu reagieren. Die Hauptmerkmale von Signalen in UNIX sind:

- Signale sind Software-Interrupts, die asynchron an Prozesse gesendet werden können.
- Sie können von einem Prozess zu einem anderen oder vom Betriebssystemkern intern versendet werden.
- Prozesse können Signalhandler definieren, um auf spezifische Signale zu reagieren.
- Das Versenden und Empfangen von Signalen wird durch den Betriebssystemkern verwaltet.

Ein wichtiger Aspekt von Signalen ist, dass gleichzeitig auftretende Signale ohne vorhersagbare Reihenfolge dem Prozess präsentiert werden. Dies kann zu Herausforderungen bei der Programmierung führen, insbesondere wenn die Reihenfolge der Signalverarbeitung kritisch ist.

Signale werden häufig für verschiedene Zwecke eingesetzt, wie zum Beispiel:

- Prozesssteuerung (z.B. SIGKILL zum Beenden eines Prozesses)
- Fehlerbehandlung (z.B. SIGSEGV bei Speicherzugriffsfehlern)
- Kommunikation zwischen Prozessen
- Zeitgesteuerte Ereignisse (z.B. SIGALRM für Timer)

Die Verwendung von Signalen erfordert sorgfältige Programmierung, da sie zu Race Conditions und anderen schwer zu debuggenden Problemen führen können.

### Pipes

Pipes sind ein klassischer UNIX-Mechanismus für die Interprozesskommunikation, der einen unidirektionalen Datenstrom zwischen Prozessen ermöglicht. Sie funktionieren nach dem FIFO-Prinzip (First In, First Out) und bieten eine einfache, aber effektive Methode für den Datenaustausch.

Pipes haben eine feste Kapazität (interner Puffer), mindestens 512 Bytes (laut POSIX Standard), typischerweise ein Vielfaches der Pagegröße. Linux verwendet standardmäßig 16 Pages als Puffer (siehe `PIPE_DEF_BUFFERS` in `include/linux/pipe_fs_i.h`), also  je nach Pagegröße z. B. 64 KiB. Die Größe kann mit der Funktion `fcntl` abgefragt und geändert werden.

Sie unterstützen blockierende Operationen für Lesen und Schreiben. UNIX gewährleistet dabei den wechselseitigen Ausschluss beim Zugriff auf Pipes.

Es gibt zwei Arten von Pipes in UNIX:

1. Unbenannte Pipes: Diese können nur zwischen verwandten Prozessen verwendet werden und werden mit dem „pipe"-Systemaufruf erstellt.
2. Benannte Pipes (FIFOs): Diese erlauben die Kommunikation zwischen nicht verwandten Prozessen und sind im Dateisystem sichtbar.

Die Funktionsweise von Pipes lässt sich wie folgt beschreiben:

- Ein schreibender Prozess wird sofort ausgeführt, wenn noch genügend Platz in der Pipe ist. Andernfalls wird er blockiert.
- Ein lesender Prozess wird blockiert, wenn er mehr Bytes lesen will, als aktuell in der Pipe vorhanden sind.

Pipes sind besonders nützlich für die Implementierung von Pipelines in Shell-Skripten und für einfache Formen der Interprozesskommunikation in UNIX-Systemen.

**Pipes in Java**

In Java werden Pipes durch die Klassen `PipedInputStream` und `PipedOutputStream` implementiert. Diese bieten eine einfache Möglichkeit für die unidirektionale Kommunikation zwischen Threads innerhalb desselben Prozesses.

Beispiel für die Verwendung von Pipes in Java:

```java
PipedOutputStream pout = new PipedOutputStream();
PipedInputStream pin = new PipedInputStream(pout);

// Schreiben in die Pipe
pout.write(data);

// Lesen aus der Pipe
int byteData = pin.read();
```

Pipes in Java sind blockierend: `write()` blockiert, wenn die Pipe voll ist, und `read()` blockiert, wenn die Pipe leer ist. Dies entspricht dem Verhalten eines begrenzten Puffers im Erzeuger-Verbraucher-Problem.

Message Passing, insbesondere in Form von Pipes, bietet eine flexible und effiziente Möglichkeit für die Interprozesskommunikation, die sowohl in lokalen als auch in verteilten Systemen eingesetzt werden kann.

### Shared Memory

Shared Memory ist ein effizienter Mechanismus zur Interprozesskommunikation in UNIX-Systemen, der es mehreren Prozessen ermöglicht, auf einen gemeinsamen Speicherbereich zuzugreifen. Dies erlaubt eine schnelle Datenübertragung zwischen Prozessen, da keine Kopieroperationen erforderlich sind.

Die Verwendung von Shared Memory in UNIX erfolgt typischerweise in drei Schritten:

1. Anlegen oder Suchen einer Shared Memory Region:

    ```
    shmid = shmget(key, size, flag)
    ```

2. Einbinden in den Adressraum eines Prozesses („Shared Memory Attach"):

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