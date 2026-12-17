---
title: Gang-Scheduling
chapter: 02-prozesse
lesson: 02-11-gang-scheduling
order: 11
---
### Gang-Scheduling

Gang-Scheduling ist eine Technik, die speziell für die Optimierung von Threads entwickelt wurde, die häufig miteinander kommunizieren. Bei diesem Verfahren werden zusammengehörige Threads als eine Gruppe („Gang“) betrachtet und gemeinsam geschedult.

Das Hauptziel des Gang-Schedulings ist es, alle Mitglieder einer Gruppe gleichzeitig auf verschiedenen CPUs laufen zu lassen, sofern genügend CPUs verfügbar sind. Dies bedeutet, dass alle Threads auf allen beteiligten CPUs ihre Zeitscheiben synchron beginnen und beenden.

Der große Vorteil dieses Ansatzes liegt in der Reduzierung von Wartezeiten bei der Inter-Thread-Kommunikation. Da alle Threads einer Gruppe gleichzeitig aktiv sind, müssen sie nicht darauf warten, dass andere Threads ihrer Gruppe CPU-Zeit erhalten. Dies kann die Effizienz von Anwendungen, die stark auf Thread-Kommunikation angewiesen sind, erheblich steigern.

Gang-Scheduling kann besonders nützlich sein in Umgebungen mit intensiver Parallelverarbeitung, wie wissenschaftlichen Berechnungen oder bestimmten Datenbankoperationen. Aus Sicht der Cache-Effizienz kann dieses Verfahren suboptimal sein, wenn die Prozesse keinen (großen) gemeinsamen Cache besitzen und gemeinsam genutzte Daten der Threads in verschiedenen Prozessor-Caches synchron gehalten werden müssen.

:::quiz{src="02-11-gang-scheduling.quiz.json"}:::
