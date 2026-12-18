---
title: POSIX-synchronisatiemechanismen
chapter: 03-synchronisation
lesson: 03-13-posix-synchronisation
order: 13
machine_translated: true
---
### Signalen

Signalen zijn een mechanisme in UNIX-systemen voor inter-procescommunicatie en processturing. Ze stellen in staat processen te informeren over opgetreden gebeurtenissen en daarop te reageren. De hoofdkenmerken van signalen in UNIX zijn:

- Signalen zijn software-interrupts die asynchroon aan processen verzonden kunnen worden.
- Ze kunnen van het ene proces naar het andere of intern door de kern van het besturingssysteem verzonden worden.
- Processen kunnen signaalhandlers definiëren om op specifieke signalen te reageren.
- Het verzenden en ontvangen van signalen wordt door de kern van het besturingssysteem beheerd.

Een belangrijk aspect van signalen is dat gelijktijdig optredende signalen zonder voorspelbare volgorde aan het proces gepresenteerd worden. Dit kan tot uitdagingen bij de programmatie leiden, in het bijzonder wanneer de volgorde van de signaalverwerking kritiek is.

Signalen worden vaak voor verschillende doeleinden ingezet, zoals bijvoorbeeld:

- Processturing (bijv. SIGKILL om een proces te beëindigen)
- Foutafhandeling (bijv. SIGSEGV bij geheugen-toegangsfouten)
- Communicatie tussen processen
- Tijdgestuurde gebeurtenissen (bijv. SIGALRM voor timers)

Het gebruik van signalen vereist zorgvuldige programmatie, omdat het tot race conditions en andere moeilijk te debuggen problemen kan leiden.

:::quiz{src="03-13-posix-synchronisation.quiz.json"}:::