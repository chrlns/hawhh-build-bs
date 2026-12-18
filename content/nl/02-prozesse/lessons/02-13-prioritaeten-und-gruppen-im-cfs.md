---
title: Prioriteiten en groepen in de CFS
chapter: 02-prozesse
lesson: 02-13-prioritaeten-und-gruppen-im-cfs
order: 13
machine_translated: true
---
### Prioriteiten en groepen in de CFS

De CFS neemt ook prioriteiten in acht en implementeert een groeperingsconcept om een eerlijke bronverdeling te waarborgen.

Prioriteiten worden in de CFS gerealiseerd door een weging van de virtuele looptijd. De formule voor de update van de virtuele looptijd luidt:

$$ \texttt{vruntime } += t \cdot ( \text{ Gewichtung basierend auf nice-Wert}) $$

Hierbij leidt een lage nice-waarde (hogere prioriteit) tot een langzamere verhoging van de vruntime, terwijl een hoge nice-waarde (lagere prioriteit) tot een snellere verhoging leidt. Dit heeft tot gevolg dat taken met lage prioriteit sneller naar rechts in de rood-zwart-boom wandelen en aldus minder vaak geselecteerd worden.

Het concept van taakgroepen stelt de CFS in staat fairness niet alleen tussen afzonderlijke taken, maar ook tussen groepen van taken te waarborgen. Elke groep krijgt een gemeenschappelijke vruntime-waarde die voor de planningsbeslissingen tussen groepen wordt gebruikt. Binnen een groep wordt dan weer het CFS-algoritme toegepast om de rekentijd eerlijk onder de groepsleden te verdelen.

Een opmerkelijke eigenschap van de CFS is haar vriendelijkheid ten opzichte van I/O-intensieve processen. Omdat dergelijke processen vaak blokkeren en minder CPU-tijd verbruiken, blijven zij tendentieel links in de rood-zwart-boom en worden zij geprefereerd geselecteerd wanneer zij uitvoeringsklaar zijn. Dit leidt tot een goede reactiviteit van het systeem bij I/O-intensieve workloads.

:::quiz{src="02-13-prioritaeten-und-gruppen-im-cfs.quiz.json"}:::