---
title: Procesplanning
chapter: 02-prozesse
lesson: 02-08-prozess-scheduling
order: 8
machine_translated: true
---
Procesplanning is een belangrijke taak van besturingssystemen, die erop is gericht de beschikbare bronnen, in het bijzonder de CPU-tijd, efficiënt te verdelen tussen concurrende processen. De processescheduler is de component van het besturingssysteem die beslist welk proces wanneer en hoe lang aan de CPU toegewezen krijgt. Deze beslissingen hebben een grote invloed op de totale prestaties en efficiëntie van het systeem.

De doelen van de procesplanning variëren naar gelang van het type systeem:

- Voor alle systemen: fairness, Policy Enforcement en balans
- Voor batchverwerkingssystemen: maximalisatie van de doorvoer en minimalisatie van de turnaround-tijd
- Voor interactieve systemen: minimalisatie van de reactietijd en waarborging van proportionaliteit
- Voor realtime systemen: inachtneming van deadlines en voorspelbaarheid

Het is belangrijk in acht te nemen dat er volgens het «No Free Lunch Theorem» (Wolpert/Macready 1997) geen universeel optimaal planningsalgoritme bestaat dat voor alle toepassinggevallen in dezelfde mate geschikt is. Daarom moeten planningsstrategieën worden aangepast aan de specifieke eisen van het respectievelijke systeem.

### Planningsalgoritmen

In dit deel beschouwen we enkele eenvoudige (of zelfs historische) planningsalgoritmen om een gevoel te krijgen voor hoe de algoritmen werken en welke fundamentele problemen de algoritmen moeten oplossen.

#### First-Come First-Served (FCFS)

Het FCFS-algoritme is een eenvoudig, niet-onderbreekbaar planningsalgoritme. Processen worden simpelweg in de volgorde van hun aankomst in de Ready-Queue (wachtrij voor uitvoeringsklare processen) verwerkt. Mensen kennen dit algoritme uit hun dagelijks leven, bijv. bij het wachten aan de kassa in de supermarkt. Hoewel FCFS eenvoudig te implementeren is, heeft het als nadeel dat ook maar kort lopende processen mogelijk lang op hun uitvoering moeten wachten wanneer ze achter een lang proces in de wachtrij staan. Dit kan leiden tot een inefficiënt gebruik van de CPU, in het bijzonder wanneer I/O-intensieve processen op CPU-intensieve processen volgen, immers in de tijd waarin het I/O-intensieve proces op hardware wacht, zou een ander proces kunnen rekenen. Het is dus niet alleen de totale doorvoer van rekentijd die suboptimaal is; ook worden de andere hardwarebronnen niet optimaal benut.

#### Shortest Job First (SJF)

SJF is een niet-onderbreekbaar algoritme dat het proces met de kortste verwachte uitvoeringstijd als volgende kiest. Deze aanpak minimaliseert de gemiddelde wachttijd voor een gegeven hoeveelheid processen. Echter, SJF veronderstelt dat de uitvoeringstijden van de processen vooraf bekend zijn, hetgeen in de praktijk vaak niet het geval is (typischerwijze alleen op batchverwerkingssystemen zoals grotere computer; in realtime systemen wordt daarentegen de onderbreekbare variant Shortest Remaining Time Next ingezet, zie de volgende les). Bovendien bestaat het gevaar dat processen met lange uitvoeringstijd verhongeren wanneer voortdurend kortere jobs binnenkomen. SJF alleen is daarom bijna nooit praktisch, tenzij er regels zijn die bijvoorbeeld de maximale wachttijd beperken.

:::image{src="../media/scheduling-gantt.svg" alt="Gantt-diagram: FCFS met lange wachttijd in de konvooi tegenover SJF met korte jobs eerst" caption="Waarom SJF een kleinere gemiddelde wachttijd oplevert dan FCFS (voorbeeldwaarden)"}:::

:::quiz{src="02-08-prozess-scheduling.quiz.json"}:::