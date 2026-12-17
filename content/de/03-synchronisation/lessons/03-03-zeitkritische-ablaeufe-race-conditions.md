---
title: Zeitkritische Abläufe (Race Conditions)
chapter: 03-synchronisation
lesson: 03-03-zeitkritische-ablaeufe-race-conditions
order: 3
---
### Zeitkritische Abläufe (Race Conditions)

Eine *Race Condition* tritt auf, wenn das Ergebnis einer Operation von der zeitlichen Abfolge oder dem Timing von anderen, unkontrollierbaren Ereignissen abhängt. In Multiprozess- oder Multithreading-Umgebungen können Race Conditions zu unvorhersehbarem Verhalten und Dateninkonsistenzen führen.

Ein typisches Beispiel für eine Race Condition ist die gleichzeitige Inkrementierung einer gemeinsam genutzten Variable durch mehrere Threads. Wenn die Operation nicht atomar ist, kann es zu fehlerhaften Ergebnissen kommen.

Ein Beispiel:
Nehmen wir einmal an, wir haben ein Bankkonto mit einem Guthaben von 100 Euro. Zwei Personen (Prozesse), Alice und Bob, die beide Zugriff auf das Konto haben, versuchen gleichzeitig, 50 Euro abzuheben.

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

:::quiz{src="03-03-zeitkritische-ablaeufe-race-conditions.quiz.json"}:::
