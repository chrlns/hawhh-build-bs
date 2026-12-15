---
title: Multiprozessor-Scheduling
chapter: 02-prozesse
lesson: 02-06-multiprozessor-scheduling
order: 6
---
Die bisher betrachteten Scheduling-Algorithmen sind davon ausgegangen, dass die CPU eine einzelne Ressource ist, die entweder belegt oder nicht belegt ist. Dies entspricht jedoch meist nicht der Realität, da inzwischen selbst Mikrocontroller mit mehreren CPU-Kernen ausgestattet sind. Im einfachsten Fall handelt es sich dabei um zwei oder mehr gleichartige CPU-Kerne, die Ressource CPU wird also vervielfältigt. Der Scheduler muss also nun rechenbereite Prozesse so auf mehrere Kerne verteilen, dass diese gleichmäßig ausgelastet sind. Gegebenenfalls müssen laufende Prozesse auch auf einen anderen Kern verschoben werden. Dabei muss der Scheduler auch die Effizienz der Prozessor-Caches berücksichtigen, die beim Verschieben auf einen anderen Kern möglicherweise ungültig werden. Zusätzlich muss der Stromverbrauch (wichtig insbesondere für Mobilgeräte) und die Abwärme berücksichtigt werden, da letzteres immer häufiger der leistungslimitierende Faktor in Computersystemen ist.

Komplexere CPUs für Desktop-Systeme oder Mobilgeräte verfügen über mehrere Typen von CPU-Kernen, beispielsweise schwächere Kerne, die wenig Strom benötigen und starke Kerne für maximale Leistungsanforderungen. Es ist also durchaus eine Herausforderung die unterschiedlichen Anforderungen auf heterogenen CPU-Kernen unter einen Hut zu bekommen.

### Symmetrisches Multiprozessing (SMP)

*[in Arbeit]*

### Time-Sharing mit gemeinsamen Prioritäts-Warteschlangen

Bei diesem Ansatz verwendet das System eine einzige, gemeinsame Ready-Queue mit Prioritäts-Warteschlangen für alle verfügbaren CPUs. Sobald eine CPU frei wird, wird ihr der Prozess (oder Thread) mit der höchsten Priorität aus der gemeinsamen Queue zugewiesen.

Dieses Verfahren bietet den Vorteil einer einfachen Implementierung und einer guten Lastverteilung, da alle CPUs gleichberechtigt auf den gesamten Pool verfügbarer Prozesse zugreifen können. Es kann jedoch zu Problemen führen, wenn Prozesse häufig zwischen verschiedenen CPUs wechseln, was die Cache-Effizienz beeinträchtigen kann. Auch in Systemen mit heterogenen CPU-Kernen ist eine gemeinsame Warteschlange ungünstig.

### Time-Sharing mit eigenen Prioritäts-Warteschlangen

Im Gegensatz zum vorherigen Ansatz verfügt bei diesem Verfahren jede CPU über ihre eigenen Prioritäts-Warteschlangen. Bei der Erzeugung wird ein Prozess (oder Thread) zunächst einer bestimmten CPU zugeordnet, typischerweise derjenigen mit der kürzesten Warteschlange.

Ein wesentlicher Vorteil dieses Ansatzes ist die verbesserte Cache-Affinität, da Prozesse in der Regel auf derselben CPU ausgeführt werden und somit von bereits im Cache vorhandenen Daten profitieren können. Um eine gleichmäßige Auslastung zu gewährleisten, ist es einer CPU erlaubt, Prozesse von anderen CPUs zu „stehlen“ (Work Stealing), falls ihre eigenen Warteschlangen vollständig leer sind.

### Gang-Scheduling

Gang-Scheduling ist eine Technik, die speziell für die Optimierung von Threads entwickelt wurde, die häufig miteinander kommunizieren. Bei diesem Verfahren werden zusammengehörige Threads als eine Gruppe („Gang“) betrachtet und gemeinsam geschedult.

Das Hauptziel des Gang-Schedulings ist es, alle Mitglieder einer Gruppe gleichzeitig auf verschiedenen CPUs laufen zu lassen, sofern genügend CPUs verfügbar sind. Dies bedeutet, dass alle Threads auf allen beteiligten CPUs ihre Zeitscheiben synchron beginnen und beenden.

Der große Vorteil dieses Ansatzes liegt in der Reduzierung von Wartezeiten bei der Inter-Thread-Kommunikation. Da alle Threads einer Gruppe gleichzeitig aktiv sind, müssen sie nicht darauf warten, dass andere Threads ihrer Gruppe CPU-Zeit erhalten. Dies kann die Effizienz von Anwendungen, die stark auf Thread-Kommunikation angewiesen sind, erheblich steigern.

Gang-Scheduling kann besonders nützlich sein in Umgebungen mit intensiver Parallelverarbeitung, wie wissenschaftlichen Berechnungen oder bestimmten Datenbankoperationen. Aus Sicht der Cache-Effizienz kann dieses Verfahren suboptimal sein, wenn die Prozesse keinen (großen) gemeinsamen Cache besitzen und gemeinsam genutzte Daten der Threads in verschiedenen Prozessor-Caches synchron gehalten werden müssen.