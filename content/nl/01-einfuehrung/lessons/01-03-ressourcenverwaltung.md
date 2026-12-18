---
title: Bronnenbeheer
chapter: 01-einfuehrung
lesson: 01-03-ressourcenverwaltung
order: 3
machine_translated: true
---
### Bronnenbeheer

Een ander centraal aspect van een besturingssysteem is het efficiënte beheer van de beschikbare hardwarebronnen (bedrijfsmiddelen) (Tanenbaum 1995, blz. 7). Dit omvat:

- CPU-tijdplanning (scheduling)
- Geheugenbeheer (hoofdgeheugen en vast geheugen)
- Beheer van invoer- en uitvoerapparaten (in het algemeen: hardware)
- Coördinatie van concurrente processen en threads

Het besturingssysteem moet garanderen dat de beperkte bronnen van het computersysteem efficiënt worden benut. Het beslist welk programma wanneer op welke bronnen mag toegang, en zorgt voor een eerlijke verdeling van de bronnen onder de lopende programma's.

Een sprekend voorbeeld van het bronnenbeheer is de gelijktijdige uitvoering van meerdere programma's. Het besturingssysteem moet beslissen hoe de CPU-tijd tussen de programma's wordt verdeeld, hoe het beschikbare hoofdgeheugen wordt toegewezen en hoe conflicten bij gelijktijdige toegang tot hardwarecomponenten worden opgelost.

Door dit omvattende bronnenbeheer maakt het besturingssysteem de efficiënte en parallelle werking van meerdere programma's op een enkel computersysteem mogelijk, wat de grondslag vormt voor moderne multitasking-systemen (Silberschatz et al. 2018). De verdere ontwikkeling van de besturingssystemen vond daarom voort uit de simpele noodzaak, omdat de complexer wordende hardware anders niet zinvol kon worden gebruikt. Een reden om een keer kort naar de geschiedenis van de besturingssystemen te kijken.

:::quiz{src="01-03-ressourcenverwaltung.quiz.json"}:::