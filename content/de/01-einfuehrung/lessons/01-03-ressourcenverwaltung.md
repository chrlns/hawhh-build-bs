---
title: Ressourcenverwaltung
chapter: 01-einfuehrung
lesson: 01-03-ressourcenverwaltung
order: 3
---
### Ressourcenverwaltung

Ein weiterer zentraler Aspekt eines Betriebssystems ist die effiziente Verwaltung der verfügbaren Hardwareressourcen (Betriebsmittel) (Tanenbaum 1995, S. 7). Dies umfasst:

- CPU-Zeitplanung (Scheduling)
- Speicherverwaltung (Arbeitsspeicher und Festspeicher)
- Verwaltung von Ein- und Ausgabegeräten (allgemein: Hardware)
- Koordination konkurrierender Prozesse und Threads

Das Betriebssystem muss sicherstellen, dass die begrenzten Ressourcen des Computersystems effizient genutzt werden. Es entscheidet, welches Programm wann auf welche Ressourcen zugreifen darf, und sorgt für eine faire Verteilung der Ressourcen unter den laufenden Programmen.

Ein anschauliches Beispiel für die Ressourcenverwaltung ist die Ausführung mehrerer Programme gleichzeitig. Das Betriebssystem muss entscheiden, wie die CPU-Zeit zwischen den Programmen aufgeteilt wird, wie der verfügbare Arbeitsspeicher zugewiesen wird und wie Konflikte bei gleichzeitigen Zugriffen auf Hardwarekomponenten gelöst werden.

Durch diese umfassende Ressourcenverwaltung ermöglicht das Betriebssystem den effizienten und parallelen Betrieb mehrerer Programme auf einem einzelnen Computersystem, was die Grundlage für moderne Multitasking-Systeme bildet (Silberschatz et al. 2018). Die Weiterentwicklung der Betriebssysteme erfolgte daher aus der simplen Notwendigkeit heraus, weil anders die komplexer werdende Hardware nicht sinnvoll verwendet werden konnte. Ein Grund sich die Geschichte der Betriebssysteme einmal kurz anzuschauen.

:::quiz{src="01-03-ressourcenverwaltung.quiz.json"}:::
