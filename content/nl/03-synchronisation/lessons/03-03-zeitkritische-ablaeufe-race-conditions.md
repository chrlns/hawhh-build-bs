---
title: Tijdkritische verlopen (race conditions)
chapter: 03-synchronisation
lesson: 03-03-zeitkritische-ablaeufe-race-conditions
order: 3
machine_translated: true
---
### Tijdkritische verlopen (race conditions)

Een *race condition* treedt op wanneer het resultaat van een operatie afhangt van de tijdsvolgorde of het timing van andere, niet-controleerbare gebeurtenissen. In multiprocess- of multithreading-omgevingen kunnen race conditions leiden tot onvoorspelbaar gedrag en gegevensinconsistenties.

Een typisch voorbeeld van een race condition is het gelijktijdig inkrementeren van een gedeelde variabele door meerdere threads. Als de operatie niet atomair is, kunnen er foutieve resultaten ontstaan.

Een voorbeeld:
Stel dat we een bankrekening hebben met een saldo van 100 euro. Twee personen (processen), Alice en Bob, die allebei toegang tot de rekening hebben, proberen gelijktijdig 50 euro op te nemen.

De opname geschiedt in twee stappen:

1. Controle van het saldo: als het saldo toereikend is, wordt de opname goedgekeurd.
2. Update van het saldo: het saldo wordt verminderd met het opgenomen bedrag.

Nu gebeurt het volgende:

- Alice controleert het saldo en ziet dat er 100 euro aanwezig zijn. Ze keurt de opname van 50 euro goed.
- Voordat Alice het saldo kan updaten, controleert Bob het saldo en ziet ook 100 euro. Hij keurt ook de opname van 50 euro goed.
- Alice update het saldo naar 50 euro ($100 - 50 = 50$).
- Bob update het saldo naar 50 euro ($100 - 50 = 50$), zonder te weten dat Alice al 50 euro heeft opgenomen.

Het resultaat is dat het saldo nu 50 euro bedraagt, hoewel er in totaal 100 euro is opgenomen. Dit is een klassiek voorbeeld van een race condition, waarbij twee processen (Alice en Bob) gelijktijdig toegang hebben tot een gedeelde resource (de bankrekening) en de resultaten inconsistent zijn.

Om race conditions te vermijden, moeten synchronisatiemechanismen zoals mutex-locks, semaphores of atomaire operaties worden ingezet, die we later nog nader zullen beschouwen. Deze zorgen ervoor dat kritieke secties van de code in een gecontroleerde, voorspelbare volgorde worden uitgevoerd.

Het detecteren en verhelpen van race conditions is een van de grootste uitdagingen in de ontwikkeling van nevenlopige systemen. Moderne ontwikkeltools en statische code-analyses kunnen helpen om potentiële race conditions vroeg te identificeren.

:::quiz{src="03-03-zeitkritische-ablaeufe-race-conditions.quiz.json"}:::