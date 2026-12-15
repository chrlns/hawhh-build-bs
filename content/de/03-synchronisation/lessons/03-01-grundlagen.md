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

:::image{src="../media/kritischer-abschnitt.svg" alt="Drei Prozesse greifen über eine Synchronisationsstelle auf einen kritischen Abschnitt zu" caption="Kritischer Abschnitt: Synchronisation sorgt dafür, dass nur ein Prozess zugleich zugreift"}:::

:::quiz{src="03-01-grundlagen.quiz.json"}:::
