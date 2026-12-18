---
title: Pipes
chapter: 03-synchronisation
lesson: 03-14-pipes
order: 14
---
### Pipes

Pipes sind ein klassischer UNIX-Mechanismus für die Interprozesskommunikation, der einen unidirektionalen Datenstrom zwischen Prozessen ermöglicht. Sie funktionieren nach dem FIFO-Prinzip (First In, First Out) und bieten eine einfache, aber effektive Methode für den Datenaustausch.

Pipes haben eine feste Kapazität (interner Puffer), mindestens 512 Bytes (laut POSIX Standard), typischerweise ein Vielfaches der Pagegröße. Linux verwendet standardmäßig 16 Pages als Puffer (siehe `PIPE_DEF_BUFFERS` in `include/linux/pipe_fs_i.h`), also  je nach Pagegröße z. B. 64 KiB. Die Größe kann mit der Funktion `fcntl` abgefragt und geändert werden.

Sie unterstützen blockierende Operationen für Lesen und Schreiben. UNIX gewährleistet dabei den wechselseitigen Ausschluss beim Zugriff auf Pipes.

Es gibt zwei Arten von Pipes in UNIX:

1. Unbenannte Pipes: Diese können nur zwischen verwandten Prozessen verwendet werden und werden mit dem „pipe“-Systemaufruf erstellt.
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

:::quiz{src="03-14-pipes.quiz.json"}:::
