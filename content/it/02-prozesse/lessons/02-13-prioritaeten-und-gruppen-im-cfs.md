---
title: Priorità e gruppi nel CFS
chapter: 02-prozesse
lesson: 02-13-prioritaeten-und-gruppen-im-cfs
order: 13
machine_translated: true
---
### Priorità e gruppi nel CFS

Il CFS tiene conto anche delle priorità e implementa un concetto di raggruppamento per garantire una equa distribuzione delle risorse.

Le priorità vengono attuate nel CFS tramite una ponderazione del tempo di esecuzione virtuale. La formula per l'aggiornamento del tempo di esecuzione virtuale (`vruntime`) è:

$$ \texttt{vruntime } += t \cdot ( \text{ Gewichtung basierend auf nice-Wert}) $$

Un valore nice basso (priorità più alta) porta a un aumento più lento della vruntime, mentre un valore nice alto (priorità più bassa) porta a un aumento più rapido. Ciò ha l'effetto che i task con priorità bassa si spostano più rapidamente verso destra nell'albero rosso-nero e vengono quindi selezionati più raramente.

Il concetto di gruppi di task consente al CFS di garantire l'equità (fairness) non solo tra singoli task, ma anche tra gruppi di task. Ogni gruppo riceve un valore vruntime comune, che viene utilizzato per le decisioni di pianificazione (scheduling) tra i gruppi. All'interno di un gruppo viene poi nuovamente applicato l'algoritmo CFS per dividere in modo equo il tempo di calcolo tra i membri del gruppo.

Una proprietà notevole del CFS è la sua cortesia nei confronti dei processi intensivi di I/O. Poiché tali processi spesso si bloccano e consumano meno tempo di CPU, tendenzialmente restano a sinistra nell'albero rosso-nero e vengono selezionati come prioritari quando sono pronti all'esecuzione. Ciò porta a una buona reattività del sistema con carichi di lavoro intensivi di I/O.

:::quiz{src="02-13-prioritaeten-und-gruppen-im-cfs.quiz.json"}:::