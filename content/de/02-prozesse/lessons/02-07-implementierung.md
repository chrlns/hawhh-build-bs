---
title: Implementierung von Prozessen und Threads
chapter: 02-prozesse
lesson: 02-07-implementierung
order: 7
---
### Implementierung in Unix/Linux

In Unix/Linux-Systemen basiert die Implementierung von Prozessen und Threads auf einem einheitlichen Konzept, das als „Task“ bezeichnet wird. Jeder Task, sei es ein Prozess oder ein Thread, wird durch eine eindeutige Task-ID identifiziert. Diese Architektur ermöglicht es dem Kernel, Prozesse und Threads weitgehend gleich zu behandeln, was sicherlich effizient ist.

Die Prozesserzeugung in Unix/Linux erfolgt traditionell durch den `fork()`-Systemaufruf. Dieser Aufruf erstellt eine exakte Kopie des aufrufenden Prozesses, wobei der neue Prozess als Kindprozess bezeichnet wird. Der `fork()`-Aufruf kehrt zweimal zurück: einmal im Elternprozess und einmal im neu erzeugten Kindprozess. Um unterschiedlichen Code in Eltern- und Kindprozess auszuführen, wird der Rückgabewert von `fork()` geprüft: ist er 0 befinden wir uns im Kindprozess.

Für die Implementierung von Threads bietet Linux eine spezielle Variante des `fork()`-Befehls: `clone()`[^fn1]. Der `clone()`-Systemaufruf bietet die Möglichkeit, den Anteil des gemeinsamen Prozesskontexts und Adressraums über Parameter präzise festzulegen. Dies ermöglicht eine feingranulare Kontrolle darüber, welche Ressourcen zwischen dem Elternprozess und dem neu erstellten Task geteilt werden sollen.

Die ersten Implementierungen von Fork waren ineffizient, weil tatsächlich der Speicher des Elternprozesses kopiert wurde. Dies geschieht heute nicht mehr, da es dank virtuellem Speicher möglich ist, den Speicher solange mit dem Elternprozess zu teilen bis ein Schreibzugriff erfolgt (copy on write). Folgt auf fork ein exec Systemaufruf fällt dieses unnötige Kopieren weg. Inzwischen existiert in der POSIX-API auch ein Systemaufruf posix_spawn, der das Erstellen eines komplett neuen Prozesses vereinfacht.

### Implementierung in Windows

Im Gegensatz zu Unix/Linux verfolgt Windows einen anderen Ansatz bei der Implementierung von Prozessen und Threads. Windows bietet eine vollständige und native Unterstützung für Threads, die als grundlegende Ausführungseinheiten betrachtet werden. Prozesse in Windows dienen primär als Container für Ressourcen, während Threads die eigentlichen ausführbaren Einheiten darstellen.

Die Prozesserzeugung in Windows erfolgt durch den Systemaufruf `CreateProcess()`. Dieser Aufruf ist umfangreicher als der Unix-`fork()` und kombiniert die Funktionalitäten von `fork()` und `exec()` in einem einzigen Aufruf. `CreateProcess()` erstellt einen neuen Prozess und lädt gleichzeitig den Programmcode in den Adressraum des neuen Prozesses. Der Aufruf gibt ein „Handle“ auf den neuen Prozess zurück, das als Objektreferenz für weitere Operationen dient.

Threads werden in Windows durch den API-Aufruf `CreateThread()` erzeugt. Jeder Thread in Windows ist ein Kernel-Level-Thread, was bedeutet, dass das Scheduling direkt vom Betriebssystemkern durchgeführt wird. Windows bietet eine Reihe von API-Funktionen für die Thread-Verwaltung, darunter `GetCurrentThread()`, `SuspendThread()`, `ResumeThread()`, `Sleep()` und `CloseHandle()`.

Ein wichtiger Unterschied zu Unix/Linux ist, dass Windows keine automatische Eltern-Kind-Beziehung zwischen Prozessen nach der Erzeugung aufrechterhält. Stattdessen bietet Windows die Möglichkeit, Prozesse durch sogenannte Job-Objekte zu gruppieren (Systemaufruf `CreateJobObject()`), was die gemeinsame Verwaltung von Prozessen ermöglicht.

[^fn1]: https://man7.org/linux/man-pages/man2/clone.2.html

:::quiz{src="02-07-implementierung.quiz.json"}:::
