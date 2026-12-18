---
title: Implementatie van processen en threads
chapter: 02-prozesse
lesson: 02-07-implementierung
order: 7
machine_translated: true
---
### Implementatie in Unix/Linux

In Unix/Linux-systemen is de implementatie van processen en threads gebaseerd op een eenheidsconcept dat «taak» (task) wordt genoemd. Elke taak, het zij een proces of een thread, wordt geïdentificeerd door een unieke taak-ID. Deze architectuur stelt de kern in staat om processen en threads grotendeels gelijk te behandelen, hetgeen zeker efficiënt is.

De procescreatie in Unix/Linux gebeurt traditioneel via de `fork()`-systeemoproep. Deze aanroep creëert een exacte kopie van het aanroepende proces, waarbij het nieuwe proces als kindproces wordt aangeduid. De `fork()`-aanroep keert tweemaal terug: eenmaal in het ouderproces en eenmaal in het nieuw gecreëerde kindproces. Om verschillende code in ouder- en kindproces uit te voeren, wordt de retourwaarde van `fork()` gecontroleerd: is hij 0, dan bevinden wij ons in het kindproces.

Voor de implementatie van threads biedt Linux een speciale variant van de `fork()`-opdracht: `clone()`[^fn1]. De `clone()`-systeemoproep biedt de mogelijkheid om het aandeel van de gemeenschappelijke procescontext en adresruimte via parameters precies vast te leggen. Dit maakt een fijngroeven controle mogelijk over welke bronnen tussen het ouderproces en de nieuw aangemaakte taak gedeeld moeten worden.

De eerste implementaties van fork waren inefficiënt, omdat inderdaad het geheugen van het ouderproces werd gekopieerd. Dit gebeurt vandaag niet meer, omdat het dankzij virtueel geheugen mogelijk is het geheugen zolang met het ouderproces te delen totdat een schrijfactie plaatsvindt (copy on write). Volgt op een fork een exec-systeemoproep, dan valt deze onnodige kopiëring weg. Inmiddels bestaat er in de POSIX-API ook een systeemoproep posix_spawn, die het aanmaken van een volledig nieuw proces vereenvoudigt.

### Implementatie in Windows

In tegenstelling tot Unix/Linux volgt Windows een andere aanpak bij de implementatie van processen en threads. Windows biedt een volledige en native ondersteuning voor threads, die als fundamentele uitvoeringseenheden worden beschouwd. Processen in Windows dienen primair als containers voor bronnen, terwijl threads de eigenlijke uitvoerbare eenheden vertegenwoordigen.

De procescreatie in Windows gebeurt via de systeemoproep `CreateProcess()`. Deze aanroep is omvangrijker dan de Unix-`fork()` en combineert de functionaliteiten van `fork()` en `exec()` in één enkele aanroep. `CreateProcess()` creëert een nieuw proces en laadt tegelijkertijd de programmacode in de adresruimte van het nieuwe proces. De aanroep geeft een «handle» naar het nieuwe proces terug, dat als objectreferentie voor verdere operaties dient.

Threads worden in Windows door de API-aanroep `CreateThread()` gecreëerd. Elke thread in Windows is een Kernel-Level-Thread, hetgeen betekent dat de planning direct door de besturingssysteemkern wordt uitgevoerd. Windows biedt een reeks API-functies voor het threadbeheer, waaronder `GetCurrentThread()`, `SuspendThread()`, `ResumeThread()`, `Sleep()` en `CloseHandle()`.

Een belangrijk verschil met Unix/Linux is dat Windows na de creatie geen automatische ouder-kindrelatie tussen processen in stand houdt. In plaats daarvan biedt Windows de mogelijkheid om processen via zogenoemde Job-objecten te groeperen (systeemoproep `CreateJobObject()`), hetgeen het gezamenlijke beheer van processen mogelijk maakt.

[^fn1]: https://man7.org/linux/man-pages/man2/clone.2.html

:::quiz{src="02-07-implementierung.quiz.json"}:::