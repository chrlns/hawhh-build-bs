---
title: Übungen und Aufgaben
chapter: 03-synchronisation
lesson: 03-19-uebungen
order: 19
---
Übungen und Aufgaben zum Thema Synchronisation:

1. Was versteht man unter einem kritischen Abschnitt?
2. Nennen Sie die sechs Kriterien, die Lösungen für wechselseitigen Ausschluss erfüllen müssen.
3. Erklären Sie den Unterschied zwischen einem Semaphor und einem Mutex.
4. Was sind die grundlegenden Operationen eines Semaphors?

5. Erläutern Sie das Konzept des Spinlocks und diskutieren Sie dessen Vor- und Nachteile.
6. Beschreiben Sie die Funktionsweise des TestAndSet-Befehls und seine Bedeutung für die Synchronisation.
7. Wie funktioniert ein Monitor und welche Vorteile bietet er gegenüber Semaphoren?
8. Erklären Sie den Unterschied zwischen blockierendem und nicht-blockierendem Senden bei Message Passing.
9. Was ist der Unterschied zwischen direkter und indirekter Adressierung bei Message Passing?

10. Implementieren Sie eine Lösung für das Erzeuger-Verbraucher-Problem mit Semaphoren in Pseudocode.
11. Erklären Sie die Funktionsweise von Barrieren und implementieren Sie eine Barriere mit Mutex in Pseudocode.
12. Vergleichen Sie die Synchronisationsmechanismen in UNIX und Windows. Welche Gemeinsamkeiten und Unterschiede gibt es?
13. Erläutern Sie die vier notwendigen Bedingungen für einen Deadlock und geben Sie für jede Bedingung ein Beispiel.
14. Beschreiben Sie den Bankier-Algorithmus zur Deadlock-Vermeidung und diskutieren Sie seine praktische Anwendbarkeit.

15. Entwerfen Sie eine Lösung für das Philosophenproblem unter Verwendung von Monitoren in Java. Erklären Sie, wie Ihre Lösung Deadlocks verhindert.
16. Implementieren Sie eine eigene Semaphor-Klasse in Java unter Verwendung von niedrigeren Synchronisationsprimitiven (z.B. `wait()` und `notify()`).
17. Vergleichen Sie die verschiedenen Strategien zur Deadlock-Behandlung (Verhinderung, Vermeidung, Erkennung und Behebung) hinsichtlich ihrer Vor- und Nachteile in realen Systemen.
18. Entwerfen Sie ein Protokoll für verteilte Synchronisation in einem Netzwerk von Computern, das Deadlocks vermeidet und effizient mit Netzwerklatenz und Ausfällen umgeht.
19. Analysieren Sie die Auswirkungen verschiedener Synchronisationsmechanismen auf die Leistung und Skalierbarkeit von Multicore-Systemen. Schlagen Sie Optimierungen für häufige Synchronisationsszenarien vor.

:::quiz{src="03-19-uebungen.quiz.json"}:::
