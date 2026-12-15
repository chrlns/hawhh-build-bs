---
title: Semaphore
chapter: 03-synchronisation
lesson: 03-03-semaphore
order: 3
---
Semaphore sind ein Konzept zur Prozesssynchronisation, das 1965 von Edsger W. Dijkstra eingeführt wurde. Ein Semaphor ist ein Sperrmechanismus, der Prozesse unter bestimmten Bedingungen blockiert oder wieder freigibt. Die Grundstruktur eines Semaphors besteht aus einer Integer-Zählvariable $S \geq 0$, einer Warteschlange für Prozesse und zwei atomaren Zugriffsfunktionen:

- P(S) („Passieren"): Versucht, die Erlaubnis zum Passieren zu erhalten. Bei S == 0 wird der Prozess in die Warteschlange eingereiht, ansonsten wird S dekrementiert und der Prozess kann eintreten.
- V(S) („Verlassen"): Signalisiert das Verlassen des kritischen Abschnitts, inkrementiert S und weckt ggf. einen wartenden Prozess auf.

Die Implementierung von Semaphoren erfolgt typischerweise durch das Betriebssystem, wobei die Nicht-Unterbrechbarkeit der Operationen durch Hardwareunterstützung (z. B. durch den „TestAndSet"-Befehl) gewährleistet wird.

### Allgemeine Semaphore

Allgemeine Semaphore werden mit einem Wert n > 0 initialisiert und können zur Verwaltung von mehreren Ressourcen verwendet werden. Die Operationen P(S) und V(S) sind wie folgt definiert:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S--;

V(S): S++;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Allgemeine Semaphore eignen sich besonders gut für die Verwaltung von Pufferspeichern und das Einhalten von Reihenfolgebedingungen, wie beim „Erzeuger-Verbraucher"-Problem.

### Binäre Semaphore (Mutex)

Ein binäres Semaphor, manchmal auch als Mutex (Mutual Exclusion) bezeichnet, ist ein Spezialfall des allgemeinen Semaphors, bei dem S nur die Werte 0 und 1 annehmen kann. Es wird typischerweise für den wechselseitigen Ausschluss beim Zugriff auf gemeinsam genutzte Ressourcen verwendet. Die Operationen sind ähnlich wie bei allgemeinen Semaphoren, jedoch wird S bei der V-Operation direkt auf 1 gesetzt:

```
P(S): while (S == 0) {
         <blockieren und warten>;
      }
      S = 0;

V(S): S = 1;
      if (<mindestens ein Prozess wartet auf S>) {
         <wecke einen wartenden Prozess>;
      }
```

Mutexe sind häufig in Programmiersprachen oder in Threading-Bibliotheken wie pthreads implementiert.

Zwar wird ein Mutex als ein Spezialfall eines Semaphores betrachtet, in Bibliotheken wie pthreads findet sich jedoch ein in der Praxis entscheidender Unterschied: Semaphore lassen sich üblicherweise von jedem Prozess ohne Einschränkungen benutzen. Jeder Prozess darf P oder S aufrufen. Ein Mutex darf üblicherweise nur von dem Prozess entsperrt werden, der es auch gesperrt hat.

### Verwaltung von Pufferspeichern

Semaphore eignen sich hervorragend für die Verwaltung von Pufferspeichern, insbesondere beim Erzeuger-Verbraucher-Problem. Hierbei werden typischerweise drei Semaphore verwendet:

- Ein Mutex S zur Synchronisation des Pufferzugriffs
- Ein allgemeines Semaphor B zur Zählung der belegten Pufferplätze
- Ein allgemeines Semaphor F zur Zählung der freien Pufferplätze

Diese Kombination ermöglicht eine effiziente und sichere Verwaltung des Puffers, indem Erzeuger und Verbraucher koordiniert werden und Überlauf- oder Unterlauffehler vermieden werden.

**Erzeuger-Verbraucher-Problem**

Das Erzeuger-Verbraucher-Problem ist ein klassisches Beispiel für die Anwendung von Semaphoren. Es beschreibt eine Situation, in der ein oder mehrere Erzeuger-Prozesse Daten in einen gemeinsamen Puffer legen, während ein oder mehrere Verbraucher-Prozesse diese Daten aus dem Puffer entnehmen. Die Herausforderung besteht darin, den Zugriff auf den Puffer zu synchronisieren und sicherzustellen, dass weder Überlauf (also zu viele Elemente für den Puffer) noch Unterlauf auftreten.

Die Lösung mit Semaphoren sieht typischerweise wie folgt aus:

```
// Initialisierung
mutex = 1; // Mutex für den Pufferzugriff
full = 0;  // Zähler für belegte Plätze
empty = n; // Zähler für freie Plätze, n = Puffergröße

// Erzeuger-Prozess
while (true) {
    item = produce_item();
    P(empty);
    P(mutex);
    insert_item(item);
    V(mutex);
    V(full);
}

// Verbraucher-Prozess
while (true) {
    P(full);
    P(mutex);
    item = remove_item();
    V(mutex);
    V(empty);
    consume_item(item);
}
```

Diese Implementierung gewährleistet, dass Erzeuger und Verbraucher koordiniert auf den Puffer zugreifen, ohne dass es zu Konflikten oder Datenverlusten kommt.