---
title: Prioritäten und Gruppen im CFS
chapter: 02-prozesse
lesson: 02-13-prioritaeten-und-gruppen-im-cfs
order: 13
---
### Prioritäten und Gruppen im CFS

Der CFS berücksichtigt auch Prioritäten und implementiert ein Gruppierungskonzept, um eine faire Ressourcenverteilung zu gewährleisten.

Prioritäten werden im CFS durch eine Gewichtung der virtuellen Laufzeit umgesetzt. Die Formel für die Aktualisierung der virtuellen Laufzeit (`vruntime`) lautet:

$$ \texttt{vruntime } += t \cdot ( \text{ Gewichtung basierend auf nice-Wert}) $$

Dabei führt ein niedriger Nice-Wert (höhere Priorität) zu einer langsameren Erhöhung der vruntime, während ein hoher Nice-Wert (niedrigere Priorität) zu einer schnelleren Erhöhung führt. Dies bewirkt, dass Tasks mit niedriger Priorität schneller nach rechts im Rot-Schwarz-Baum wandern und somit seltener ausgewählt werden.

Das Konzept der Task-Gruppen ermöglicht es dem CFS, Fairness nicht nur zwischen einzelnen Tasks, sondern auch zwischen Gruppen von Tasks zu gewährleisten. Jede Gruppe erhält einen gemeinsamen vruntime-Wert, der für die Scheduling-Entscheidungen zwischen Gruppen verwendet wird. Innerhalb einer Gruppe wird dann wiederum der CFS-Algorithmus angewendet, um die Rechenzeit fair unter den Gruppen-Mitgliedern aufzuteilen.

Eine bemerkenswerte Eigenschaft des CFS ist seine Freundlichkeit gegenüber I/O-lastigen Prozessen. Da solche Prozesse oft blockieren und weniger CPU-Zeit verbrauchen, bleiben sie tendenziell links im Rot-Schwarz-Baum und werden bevorzugt ausgewählt, wenn sie rechenbereit sind. Dies führt zu einer guten Reaktionsfähigkeit des Systems bei I/O-intensiven Workloads.

:::quiz{src="02-13-prioritaeten-und-gruppen-im-cfs.quiz.json"}:::
