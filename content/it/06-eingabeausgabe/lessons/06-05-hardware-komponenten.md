---
title: Osservazioni sui singoli componenti hardware
chapter: 06-eingabeausgabe
lesson: 06-05-hardware-komponenten
order: 5
machine_translated: true
---
L'esame di componenti hardware specifici è importante per la comprensione dei sistemi operativi moderni, poiché tali componenti influenzano in modo determinante le prestazioni e le funzionalità del sistema nel suo complesso. In questa sezione ci occuperemo di memorie di massa, orologi e timer, nonché di dispositivi di output, discutendone il significato per i sistemi operativi.

### Memorie di massa

Le memorie di massa costituiscono la spina dorsale dell'archiviazione persistente dei dati nei sistemi informatici. Si possono suddividere grossomodo in due categorie: dischi rigidi meccanici e unità a stato solido (Solid-State-Drives, SSD).

#### Dischi rigidi meccanici

I dischi rigidi meccanici, noti anche come Hard Disk Drives (HDD), si basano su dischi magnetici rotanti. L'accesso ai dati avviene tramite teste di lettura/scrittura mobili, il che determina tempi di accesso e velocità di trasferimento caratteristici, limitati dalla meccanica.

L'accesso ai dischi rigidi richiede algoritmi complessi, che devono tenere conto di fattori come la posizione della traccia, il numero del settore e i movimenti della testa. I sistemi operativi implementano spesso algoritmi di pianificazione (scheduling) come SCAN o C-SCAN per ottimizzare l'efficienza degli accessi al disco.

#### Unità a stato solido (SSD)

Le unità a stato solido rappresentano una generazione più recente di supporti di memorizzazione, basati sulla tecnologia di memoria flash. A differenza degli HDD, le SSD non hanno parti in movimento, il che determina tempi di accesso notevolmente inferiori e velocità di trasferimento più elevate.

Le SSD offrono accesso casuale ai dati, il che semplifica l'implementazione dei meccanismi di accesso. Esse pongono però nuove sfide per il sistema operativo, in particolare nell'ambito del wear leveling. Poiché le celle di memoria nelle SSD hanno un numero limitato di cicli di scrittura, gli algoritmi del controller devono garantire una distribuzione omogenea degli accessi in scrittura, per massimizzare la durata del supporto.

### Orologi e timer

Orologi e timer sono di importanza decisiva per i seguenti aspetti del sistema operativo:

- pianificazione dei processi: le porzioni di tempo (time slicing) dei processi sono controllate dai timer.
- gestione dei tempi di attesa sulle risorse hardware
- controllo della frequenza di aggiornamento nelle uscite grafiche
- sincronizzazione di processi e thread
- bilanciamento delle code del sistema

I sistemi operativi distinguono tra tempo assoluto (ora di sistema) e tempo relativo (intervalli di tempo per operazioni specifiche).

#### Implementazione in Linux

Nel kernel Linux il tempo viene misurato principalmente mediante l'interrupt del timer di sistema. Questo interrupt viene generato a una frequenza fissa, denominata *tick rate*, definita dalla costante HZ. I valori tipici di HZ sono compresi tra 100 e 1000 Hz, a seconda dell'architettura e della configurazione di sistema.

L'interrupt del timer svolge diversi compiti importanti:

- aggiornamento del tempo di attività (uptime) del sistema e dell'orologio di sistema
- bilanciamento delle run queue nei sistemi multiprocessore
- verifica delle porzioni di tempo dei processi e avvio di cambi di task
- avvio di altri timer basati su software
- aggiornamento delle statistiche di sistema

La scelta della tick rate ottimale è un compromesso tra l'accuratezza della misurazione del tempo e l'overhead di sistema dovuto a interrupt frequenti. Con una tick rate elevata i timer funzionano in modo più preciso e il sistema reagisce in modo più interattivo agli input esterni; il throughput complessivo sarà però inferiore a causa del maggiore overhead da interrupt. Con una tick rate bassa i timer funzionano in modo sempre meno preciso e il sistema non reagisce più in modo così interattivo. In compenso, il throughput complessivo sarà più elevato per i processi intensivi di calcolo.

:::quiz{src="06-05-hardware-komponenten.quiz.json"}:::