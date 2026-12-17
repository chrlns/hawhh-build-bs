---
title: Das Philosophenproblem
chapter: 03-synchronisation
lesson: 03-02-das-philosophenproblem
order: 2
---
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
