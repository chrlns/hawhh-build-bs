---
title: Threadverwaltung und -scheduling
chapter: 02-prozesse
lesson: 02-06-threadverwaltung-und-scheduling
order: 6
---
### Threadverwaltung und -scheduling

Die Verwaltung und das Scheduling von Threads können auf zwei grundlegenden Ebenen erfolgen: auf Betriebssystemebene (Kernel-Level Threads) oder auf Anwendungsebene (User-Level Threads). Bei Kernel-Level Threads übernimmt das Betriebssystem die vollständige Verwaltung. Dies ist der Normalfall für moderne Betriebssysteme. Dies ermöglicht es dem Betriebssystem, Threads direkt zu planen und zu verwalten, was nützlich ist, wenn ein Thread blockiert wird, da ein anderer Thread desselben Prozesses sofort die CPU nutzen kann.

User-Level Threads werden dagegen vom Anwendungsprozess selbst verwaltet, ohne dass der Kernel davon Kenntnis hat. Dies kann in Systemen nützlich sein, die keine native Thread-Unterstützung bieten, hat aber den Nachteil, dass ein blockierender Thread den gesamten Prozess blockieren kann.

Das Scheduling von Threads folgt ähnlichen Prinzipien wie das Prozess-Scheduling, mit Algorithmen wie Round-Robin oder prioritätsbasiertem Scheduling. In Multiprozessor-Systemen kommen spezielle Techniken wie *Gang*-Scheduling zum Einsatz, bei dem zusammengehörige Threads als Gruppe auf verschiedenen CPUs gleichzeitig ausgeführt werden. Damit wird verhindert, dass Prozesse mit vielen Threads mehr Ressourcen erhalten als Prozesse mit nur einem Thread.

### Probleme beim Multi-Threading

*[in Arbeit]*

### Threads in Java

Die Programmiersprache Java bietet eine integrierte Unterstützung für Threads. Die Hauptkonzepte der Thread-Programmierung in Java umfassen:

- Die `Thread`-Klasse und das `Runnable`-Interface
- Methoden zur Thread-Erstellung, -Steuerung und -Synchronisation
- Das `synchronized`-Schlüsselwort für Thread-Sicherheit

Es existierende weitere Multithreading-Konzepte (z. B. ThreadPools) und Synchronisationsmechanismen in Jave, die wir hier an dieser Stelle aussparen.

Ein Java-Thread kann durch Erweiterung der `Thread`-Klasse oder Implementierung des `Runnable`-Interfaces erstellt werden. Die `run()`-Methode definiert den Code, der im Thread ausgeführt wird. Threads werden mit der `start()`-Methode gestartet, die intern die `run()`-Methode aufruft. Typischerweise werden Java-Threads auf Betriebssystem-Threads abgebildet, zwingend vorgeschrieben ist dies nicht. Es ist denkbar (und JVMs für Embedded Systeme tun dies auch), Java-Threads als User-Level-Threads („Green“-Threads) zu implementieren.

### POSIX-Threads

POSIX-Threads, oft als `pthreads` bezeichnet, sind ein standardisiertes C-Programmierinterface für die Erstellung und Verwaltung von Threads in C/C++ und damit kompatiblen Programmiersprachen. Sie bieten eine plattformübergreifende API für Thread-Programmierung in Unix-ähnlichen Betriebssystemen. Wichtige Funktionen der pthreads-API umfassen:

- `pthread_create()` zum Erstellen neuer Threads
- `pthread_join()` zum Warten auf die Beendigung eines Threads
- `pthread_mutex_lock()` und `pthread_mutex_unlock()` für die Thread-Synchronisation
