---
title: Oefeningen en opdrachten
chapter: 03-synchronisation
lesson: 03-19-uebungen
order: 19
machine_translated: true
---
Oefeningen en opdrachten over het thema synchronisatie:

1. Wat verstaat men onder een kritieke sectie?
2. Noem de zes criteria waaraan oplossingen voor wederzijdse uitsluiting moeten voldoen.
3. Leg het verschil uit tussen een semaphore en een mutex.
4. Wat zijn de basisoperaties van een semaphore?

5. Licht het concept van spinlocks toe en bespreek de voor- en nadelen ervan.
6. Beschrijf de werking van de TestAndSet-instructie en haar betekenis voor de synchronisatie.
7. Hoe werkt een monitor en welke voordelen biedt hij ten opzichte van semaphores?
8. Leg het verschil uit tussen blokkerend en niet-blokkerend verzenden bij message passing.
9. Wat is het verschil tussen directe en indirecte adressering bij message passing?

10. Implementeer een oplossing voor het producent-consumentprobleem met semaphores in pseudocode.
11. Leg de werking van barrières uit en implementeer een barrière met mutex in pseudocode.
12. Vergelijk de synchronisatiemechanismen in UNIX en Windows. Welke overeenkomsten en verschillen zijn er?
13. Licht de vier noodzakelijke voorwaarden voor een deadlock toe en geef voor elke voorwaarde een voorbeeld.
14. Beschrijf het bankiersalgoritme voor deadlock-vermijding en bespreek de praktische toepasbaarheid ervan.

15. Ontwerp een oplossing voor het filosofenprobleem met behulp van monitoren in Java. Leg uit hoe uw oplossing deadlocks verhindert.
16. Implementeer een eigen semaphore-klasse in Java met behulp van lagere synchronisatie-primitieven (bijv. `wait()` en `notify()`).
17. Vergelijk de verschillende strategieën voor deadlock-behandeling (preventie, vermijding, detectie en herstel) naar hun voor- en nadelen in reale systemen.
18. Ontwerp een protocol voor verdeelde synchronisatie in een netwerk van computers dat deadlocks vermijdt en efficiënt omgaat met netwerklatentie en uitval.
19. Analyseer de effecten van verschillende synchronisatiemechanismen op de prestaties en schaalbaarheid van multicore-systemen. Stel optimalisaties voor voor veelvoorkomende synchronisatiescenario's voor.

:::quiz{src="03-19-uebungen.quiz.json"}:::