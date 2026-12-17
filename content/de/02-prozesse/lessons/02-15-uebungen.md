---
title: Übungen und Aufgaben
chapter: 02-prozesse
lesson: 02-15-uebungen
order: 15
---
Aufgaben zum Thema Prozesse:

1. Was ist der Unterschied zwischen einem Programm und einem Prozess?
2. Nennen Sie die drei Hauptzustände eines Prozesses.
3. Was ist ein Prozesskontrollblock (PCB) und welche Informationen enthält er?
4. Erklären Sie den Unterschied zwischen einem Thread und einem Prozess.
5. Was versteht man unter „Pseudo-Parallelität“ bei Prozessen?
6. Beschreiben Sie das typische Prozesslayout im Hauptspeicher.
7. Erklären Sie die Funktionsweise des `fork()`-Systemaufrufs in Unix/Linux.
8. Was ist der Zweck des `exec()`-Systemaufrufs und warum genügt nicht nur `fork()` zur Prozesserstellung?
9. Welche Vorteile bieten Threads gegenüber Prozessen?
10. Erläutern Sie den Unterschied zwischen Kernel-Level-Threads und User-Level-Threads.
11. Vergleichen Sie die Prozesserzeugung in Unix/Linux mit der in Windows.
12. Erklären Sie das Konzept des Multilevel-Feedback-Queueing beim Scheduling.
13. Beschreiben Sie die Funktionsweise des Round-Robin-Scheduling-Algorithmus und diskutieren Sie seine Vor- und Nachteile.
14. Wie funktioniert das prioritätsbasierte Scheduling in Windows? Erläutern Sie die verschiedenen Prioritätsklassen.
15. Erklären Sie das Konzept des Gang-Schedulings bei Multiprozessor-Systemen.
16. Implementieren Sie in Java ein Programm, das mehrere Threads erstellt und deren Ausführung koordiniert. Verwenden Sie dabei die Methoden `sleep()`, `interrupt()` und `join()`.
17. Erläutern Sie die Funktionsweise des Completely Fair Scheduler (CFS) in Linux. Wie wird dabei Fairness zwischen den Prozessen gewährleistet?
18. Vergleichen Sie die verschiedenen Scheduling-Algorithmen (FCFS, SJF, SRTF, Round-Robin, Prioritätsbasiert) hinsichtlich ihrer Eignung für unterschiedliche Anwendungsszenarien (Batch-Verarbeitung, interaktive Systeme, Echtzeitsysteme).
19. Entwerfen Sie ein Scheduling-Verfahren für ein Multiprozessor-System, das sowohl eine gute Lastverteilung als auch eine effiziente Nutzung von Cache-Inhalten gewährleistet.
20. Analysieren Sie die Auswirkungen verschiedener Zeitscheiben-Größen beim Round-Robin-Scheduling auf die System-Performance. Berücksichtigen Sie dabei den Trade-off zwischen Antwortzeit und Overhead durch Kontextwechsel.

:::quiz{src="02-15-uebungen.quiz.json"}:::
