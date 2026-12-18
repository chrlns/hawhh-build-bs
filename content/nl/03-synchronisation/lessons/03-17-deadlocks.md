---
title: Deadlocks
chapter: 03-synchronisation
lesson: 03-17-deadlocks
order: 17
machine_translated: true
---
Een deadlock, ook aangeduid als klemming, is een toestand in een systeem met meerdere processen, waarbij een set van processen (minstens twee) geblokkeerd is en elk proces wacht op een gebeurtenis die alleen door een ander proces uit deze set kan worden veroorzaakt. Deze toestand leidt tot een blokkade van het systeem, aangezien geen van de betrokken processen kan voortschrijden.

Een klassiek voorbeeld van een deadlock is het reeds vermelde «filosofenprobleem».

Een ander voorbeeld is de «resource-deadlock» in besturingssystemen:

```
Prozess P1:              Prozess P2:
Drucker.P                Scanner.P
Scanner.P                Drucker.P
Aufgabe bearbeiten       Aufgabe bearbeiten
Drucker.V                Scanner.V
Scanner.V                Drucker.V
```

Wanneer P1 de printer en P2 de scanner heeft belegd, wachten beide processen op de respectievelijk andere resource en kunnen niet doorgaan.

### Noodzakelijke voorwaarden voor deadlocks

Voor het optreden van een deadlock moeten vier voorwaarden tegelijk vervuld zijn (Coffman/Elphick/Shoshani 1971):

1. **Wederzijdse uitsluiting (Mutual Exclusion):** minstens één resource moet exclusief door elk betrokken proces gebruikt worden.
2. **Houden en wachten (Hold and Wait):** processen houden reeds resources vast terwijl ze op verdere wachten.
3. **Geen verdringing (No Preemption):** resources kunnen een proces niet gedwongen ontnomen worden.
4. **Circulair wachten (Circular Wait):** er bestaat een circulaire keten van processen, waarbij elk wacht op een resource die door het volgende proces in de keten wordt vastgehouden.

Deze voorwaarden, ook bekend als Coffman-voorwaarden, zijn noodzakelijk maar niet voldoende voor het optreden van een deadlock. Dit betekent dat een deadlock alleen kan optreden wanneer alle vier de voorwaarden vervuld zijn, maar niet per se hoeft op te treden, zelfs wanneer alle voorwaarden vervuld zijn.

:::image{src="../media/deadlock-bedingungen.svg" alt="De vier Coffman-voorwaarden: wederzijdse uitsluiting, houden en wachten, geen verdringing, circulair wachten" caption="De vier Coffman-voorwaarden — een deadlock vereist alle tegelijk"}:::

:::quiz{src="03-17-deadlocks.quiz.json"}:::