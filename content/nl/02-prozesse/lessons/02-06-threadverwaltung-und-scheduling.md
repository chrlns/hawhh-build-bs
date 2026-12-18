---
title: Threadbeheer en -planning
chapter: 02-prozesse
lesson: 02-06-threadverwaltung-und-scheduling
order: 6
machine_translated: true
---
### Threadbeheer en -planning

Het beheer en de planning van threads kunnen op twee fundamentele niveaus gebeuren: op besturingssysteemniveau (Kernel-Level Threads) of op applicatieniveau (User-Level Threads). Bij Kernel-Level Threads neemt het besturingssysteem het volledige beheer op zich. Dit is de normale toestand voor moderne besturingssystemen. Dit stelt het besturingssysteem in staat om threads direct te plannen en te beheren, hetgeen nuttig is wanneer een thread geblokkeerd wordt, omdat een andere thread van hetzelfde proces onmiddellijk de CPU kan benutten.

User-Level Threads daarentegen worden door het applicatieproces zelf beheerd, zonder dat de kern daarvan op de hoogte is. Dit kan nuttig zijn in systemen die geen native thread-ondersteuning bieden, maar heeft als nadeel dat een blokkerende thread het volledige proces kan blokkeren.

De planning van threads volgt vergelijkbare beginselen als de procesplanning, met algoritmen zoals Round-Robin of prioriteitgebaseerde planning. In multiprocessorsystemen worden speciale technieken zoals *Gang*-Scheduling ingezet, waarbij samenbehorende threads als groep op verschillende CPU's tegelijkertijd worden uitgevoerd. Daarmee wordt verhinderd dat processen met vele threads meer bronnen ontvangen dan processen met slechts één thread.

### Problemen bij multi-threading

*[in uitvoering]*

### Threads in Java

De programmeertaal Java biedt ingebouwde ondersteuning voor threads. De belangrijkste concepten van thread-programmering in Java omvatten:

- De klasse `Thread` en het interface `Runnable`
- Methodes voor threadcreatie, -sturing en -synchronisatie
- Het trefwoord `synchronized` voor thread-veiligheid

Er bestaan daarnaast Multithreading-concepten (bijv. ThreadPools) en synchronisatiemechanismen in Java, die wij hier op deze plaats buiten beschouwing laten.

Een Java-thread kan worden gecreëerd door uitbreiding van de klasse `Thread` of implementatie van het interface `Runnable`. De methode `run()` definieert de code die in de thread wordt uitgevoerd. Threads worden gestart met de methode `start()`, die intern de methode `run()` aanroept. Typischerwijze worden Java-threads op besturingssysteem-threads afgebeeld; verplicht is dit niet. Het is denkbaar (en JVMs voor embedded systemen doen dit ook) om Java-threads als User-Level-Threads («Green»-threads) te implementeren.

### POSIX-threads

POSIX-threads, vaak aangeduid als `pthreads`, zijn een gestandaardiseerd C-programmeerinterface voor de creatie en het beheer van threads in C/C++ en dus compatibele programmeertalen. Ze bieden een platformonoverschrijdende API voor thread-programmering in Unix-achtige besturingssystemen. Belangrijke functies van de pthreads-API omvatten:

- `pthread_create()` voor het aanmaken van nieuwe threads
- `pthread_join()` voor het wachten op de beëindiging van een thread
- `pthread_mutex_lock()` en `pthread_mutex_unlock()` voor de thread-synchronisatie