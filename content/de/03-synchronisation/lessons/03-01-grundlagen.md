---
title: Einführung und Grundlagen
chapter: 03-synchronisation
lesson: 03-01-grundlagen
order: 1
---
## Überblick

In modernen Betriebssystemen laufen viele Prozesse gleichzeitig ab und konkurrieren um gemeinsame Ressourcen. Diese Nebenläufigkeit bringt erhebliche Herausforderungen mit sich: Wie kann der Zugriff auf gemeinsam genutzte Ressourcen geregelt werden? Wie lassen sich Probleme vermeiden, die durch gleichzeitigen Zugriff entstehen können? Und was ist zu tun, wenn es doch zu Konflikten kommt?

Dieses Kapitel befasst sich mit den grundlegenden Konzepten und Mechanismen zur Synchronisation von Prozessen und Threads sowie mit dem Problem der Verklemmungen (Deadlocks). Wir beginnen mit einer Einführung in die Problematik und betrachten grundlegende Konzepte wie kritische Abschnitte und Race Conditions. Anschließend untersuchen wir verschiedene Lösungsansätze, angefangen bei einfachen Techniken wie aktivem Warten bis hin zu fortgeschrittenen Konzepten wie Semaphoren, Barrieren und Monitoren.

Ein besonderer Fokus liegt auf der praktischen Umsetzung dieser Konzepte in realen Betriebssystemen. Wir werden sowohl die Synchronisationsmechanismen von UNIX-basierten Systemen als auch die von Windows betrachten. Dabei gehen wir auf spezifische Implementierungen wie Signale, Pipes, Shared Memory und Message Queues ein.

Abschließend widmen wir uns dem Thema der Deadlocks. Wir werden untersuchen, wie Verklemmungen entstehen, welche Bedingungen dafür erfüllt sein müssen und welche Strategien es gibt, um Deadlocks zu verhindern, zu vermeiden oder zu beheben.

In modernen Betriebssystemen ist die Verwaltung konkurrierender Prozesse und Threads eine zentrale Herausforderung. Die Notwendigkeit für Synchronisation ergibt sich aus der Tatsache, dass mehrere Prozesse oder Threads gleichzeitig um gemeinsame Ressourcen konkurrieren oder auf koordinierte Weise zusammenarbeiten müssen. Dies führt zu komplexen Szenarien, in denen die korrekte Reihenfolge von Operationen und der exklusive Zugriff auf geteilte Daten sichergestellt werden muss.

Die Hauptprobleme, die durch Synchronisationsmechanismen adressiert werden, sind:

- Wechselseitiger Ausschluss (Mutual Exclusion): Sicherstellen, dass nur ein Prozess oder Thread zu einem Zeitpunkt auf eine gemeinsame Ressource zugreift.
- Ablaufsteuerung bei Abhängigkeiten: Gewährleisten, dass bestimmte Operationen in einer vorgegebenen Reihenfolge ausgeführt werden.
- Prozess-Kommunikation: Ermöglichen des kontrollierten Datenaustauschs zwischen Prozessen oder Threads.

Die Herausforderung besteht darin, diese Probleme effizient zu lösen, ohne die Leistung des Systems zu beeinträchtigen oder unerwünschte Nebeneffekte wie Deadlocks oder Livelocks zu verursachen.

### Kritische Abschnitte

Ein kritischer Abschnitt (critical section) ist ein Codebereich, in dem ein Prozess oder Thread auf gemeinsam genutzte Ressourcen zugreift. Um die Datenintegrität zu wahren und Inkonsistenzen zu vermeiden, muss sichergestellt werden, dass sich zu jedem Zeitpunkt höchstens ein Prozess in einem kritischen Abschnitt befindet.

### Das Philosophenproblem

Das Philosophenproblem, erstmals von Edsger Dijkstra formuliert, ist ein klassisches Beispiel für Synchronisationsprobleme in der Informatik. Es veranschaulicht die Herausforderungen bei der Ressourcenzuweisung und dem Vermeiden von Deadlocks.

Das Problem beschreibt eine Situation, in der $n$ Philosophen an einem runden Tisch sitzen. Jeder Philosoph hat einen Teller mit Spaghetti vor sich und eine Gabel zwischen sich und seinem Nachbarn. Um essen zu können, benötigt ein Philosoph zwei Gabeln. Die Philosophen wechseln zwischen Denken und Essen, wobei sie zum Essen beide benachbarten Gabeln aufnehmen müssen.

Die Herausforderung besteht darin, einen Algorithmus zu entwickeln, der es allen Philosophen ermöglicht, abwechselnd zu essen, ohne dass es zu Problemen kommt (z.B. wenn alle gleichzeitig die rechte Gabel aufnehmen und auf die linke warten) oder einzelne Philosophen verhungern (d.h. nie die Chance bekommen zu essen).

*[in Arbeit]*

### Anforderungen an Lösungen für wechselseitigen Ausschluss

Effektive Lösungen für den wechselseitigen Ausschluss müssen folgende Kriterien erfüllen:

1. *Wechselseitiger Ausschluss*: Es darf sich zu keinem Zeitpunkt mehr als ein Prozess im kritischen Abschnitt befinden.
2. *Fortschritt*: Prozesse außerhalb des kritischen Abschnitts dürfen andere Prozesse nicht am Eintritt in den kritischen Abschnitt hindern.
3. *Beschränkte Wartezeit*: Kein Prozess darf unendlich lange auf den Eintritt in den kritischen Abschnitt warten müssen.
4. *Leistung*: Die Lösung sollte die Systemleistung nicht übermäßig beeinträchtigen.
5. *Fairness*: Alle Prozesse sollten gleiche Chancen haben, in den kritischen Abschnitt einzutreten.
6. *Skalierbarkeit*: Die Lösung sollte auch bei einer großen Anzahl von Prozessen effizient funktionieren.

### Zeitkritische Abläufe (Race Conditions)

Eine *Race Condition* tritt auf, wenn das Ergebnis einer Operation von der zeitlichen Abfolge oder dem Timing von anderen, unkontrollierbaren Ereignissen abhängt. In Multiprozess- oder Multithreading-Umgebungen können Race Conditions zu unvorhersehbarem Verhalten und Dateninkonsistenzen führen.

Ein typisches Beispiel für eine Race Condition ist die gleichzeitige Inkrementierung einer gemeinsam genutzten Variable durch mehrere Threads. Wenn die Operation nicht atomar ist, kann es zu fehlerhaften Ergebnissen kommen.

Ein Beispiel:
Nehmen wir einmal an wir haben ein Bankkonto mit einem Guthaben von 100 Euro. Zwei Personen (Prozesse), Alice und Bob, die beide Zugriff auf das Konto haben, versuchen gleichzeitig, 50 Euro abzuheben.

Die Abhebung erfolgt in zwei Schritten:

1. Überprüfung des Guthabens: Wenn das Guthaben ausreichend ist, wird die Abhebung genehmigt.
2. Aktualisierung des Guthabens: Das Guthaben wird um den abgehobenen Betrag reduziert.

Nun passiert Folgendes:

- Alice überprüft das Guthaben und sieht, dass 100 Euro vorhanden sind. Sie genehmigt die Abhebung von 50 Euro.
- Bevor Alice das Guthaben aktualisieren kann, überprüft Bob das Guthaben und sieht auch 100 Euro. Er genehmigt ebenfalls die Abhebung von 50 Euro.
- Alice aktualisiert das Guthaben auf 50 Euro ($100 - 50 = 50$).
- Bob aktualisiert das Guthaben auf 50 Euro ($100 - 50 = 50$), ohne zu wissen, dass Alice bereits 50 Euro abgehoben hat.

Das Ergebnis ist, dass das Guthaben jetzt 50 Euro beträgt, obwohl insgesamt 100 Euro abgehoben wurden. Das ist ein klassisches Beispiel für eine Race Condition, bei der zwei Prozesse (Alice und Bob) gleichzeitig auf eine gemeinsame Ressource (das Bankkonto) zugreifen und die Ergebnisse inkonsistent sind.

Um Race Conditions zu vermeiden, müssen Synchronisationsmechanismen wie Mutex-Locks, Semaphore oder atomare Operationen eingesetzt werden, die wir später noch genauer betrachten. Diese stellen sicher, dass kritische Abschnitte des Codes in einer kontrollierten, vorhersehbaren Reihenfolge ausgeführt werden.

Die Erkennung und Behebung von Race Conditions ist eine der größten Herausforderungen in der Entwicklung von nebenläufigen Systemen. Moderne Entwicklungswerkzeuge und statische Codeanalysen können helfen, potenzielle Race Conditions frühzeitig zu identifizieren.