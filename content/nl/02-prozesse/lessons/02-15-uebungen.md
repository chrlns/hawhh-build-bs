---
title: Oefeningen en opgaven
chapter: 02-prozesse
lesson: 02-15-uebungen
order: 15
machine_translated: true
---
Opgaven over het onderwerp processen:

1. Wat is het verschil tussen een programma en een proces?
2. Noem de drie hoofdtoestanden van een proces.
3. Wat is een procescontroleblok (PCB) en welke informatie bevat het?
4. Leg het verschil uit tussen een thread en een proces.
5. Wat verstaat men onder «pseudo-paralleliteit» bij processen?
6. Beschrijf de typische procesindeling in het hoofdgeheugen.
7. Leg de werking van de `fork()`-systeemoproep in Unix/Linux uit.
8. Wat is het doel van de `exec()`-systeemoproep en waarom volstaat niet alleen `fork()` voor procescreatie?
9. Welke voordelen bieden threads ten opzichte van processen?
10. Leg het verschil uit tussen Kernel-Level-Threads en User-Level-Threads.
11. Vergelijk de procescreatie in Unix/Linux met die in Windows.
12. Leg het concept van Multilevel-Feedback-Queueing bij de planning uit.
13. Beschrijf de werking van het Round-Robin-planningsalgoritme en bespreek de voor- en nadelen ervan.
14. Hoe werkt prioriteitgebaseerde planning in Windows? Leg de verschillende prioriteitsklassen uit.
15. Leg het concept van Gang-Scheduling bij multiprocessorsystemen uit.
16. Implementeer in Java een programma dat meerdere threads creëert en hun uitvoering coördineert. Gebruik daarvoor de methodes `sleep()`, `interrupt()` en `join()`.
17. Leg de werking van de Completely Fair Scheduler (CFS) in Linux uit. Hoe wordt daarbij fairness tussen de processen waarborgd?
18. Vergelijk de verschillende planningsalgoritmen (FCFS, SJF, SRTF, Round-Robin, prioriteitgebaseerd) wat betreft hun geschiktheid voor verschillende toepassingsscenario's (batchverwerking, interactieve systemen, realtime systemen).
19. Ontwerp een planningmethode voor een multiprocessorsysteem die zowel een goede lastenverdeling als een efficiënt gebruik van cache-inhouden waarborgd.
20. Analyseer de gevolgen van verschillende tijdsleuf-groottes bij Round-Robin-planning voor de systeemprestaties. Neem daarbij de afweging tussen reactietijd en overhead door contextwissels in acht.

:::quiz{src="02-15-uebungen.quiz.json"}:::