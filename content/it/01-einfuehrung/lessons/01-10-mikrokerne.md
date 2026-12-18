---
title: Microkernel
chapter: 01-einfuehrung
lesson: 01-10-mikrokerne
order: 10
machine_translated: true
---
### Microkernel

Come reazione agli svantaggi dei sistemi monolitici si sviluppò l'approccio del microkernel. In questa struttura il kernel contiene solo le funzioni minimalmente necessarie, mentre la maggior parte dei servizi di sistema viene esternalizzata in modalità utente.

Il microkernel è tipicamente responsabile di compiti fondamentali come la gestione dei processi, la comunicazione semplice tra processi e la gestione basilare della memoria. Altri servizi come i file system, i driver di dispositivo e i protocolli di rete vengono eseguiti come processi separati in modalità utente (o in una modalità con diritti ridotti, ad es. Ring 1/2 nell'architettura x86).

Questa struttura modulare offre diversi vantaggi. Essa migliora la stabilità del sistema, poiché un errore in un servizio non compromette necessariamente l'intero sistema. Ad esempio, un servizio andato in crash può essere semplicemente riavviato dal kernel. I servizi vengono eseguiti in modo separato, l'accesso da un servizio a un altro è possibile solo tramite interfacce definite. Inoltre, la struttura modulare agevola l'estendibilità e la manutenibilità del sistema, poiché le componenti possono essere sostituite o aggiornate più facilmente.

Il prezzo di questa flessibilità è però, rispetto al kernel monolitico, spesso una minore capacità operativa a causa dell'overhead dovuto a frequenti cambi di contesto (quindi il passaggio tra programmi in esecuzione) e comunicazione tra processi (comunicazione tra programmi in esecuzione). Il passaggio tra diversi livelli di autorizzazione, ad es. tra Ring 0 e Ring 3, era nelle vecchie architetture di processore sfavorevole dal punto di vista delle prestazioni, poiché in molti casi, con questi passaggi, era necessario invalidare le cache, affinché non fossero accidentalmente visibili dati di un livello di autorizzazione in un altro. Questo oggi, grazie alla marcatura (tagging) delle cache line, di norma non è più necessario (ARM 2009).

Esempi noti di sistemi a microkernel sono MINIX[^fn1] e GNU Hurd[^fn2].

### Modello client-server

Il modello client-server amplifica il concetto di microkernel ed è particolarmente adatto per sistemi distribuiti e grandi cluster di calcolatori. In questa struttura il sistema si basa su un microkernel, ma i servizi possono essere forniti anche attraverso una rete.

Questa architettura consente un'elevata scalabilità e flessibilità, poiché i servizi possono essere aggiunti o rimossi dinamicamente e possono anche essere distribuiti su più macchine fisiche. Si presta particolarmente bene per applicazioni in ambienti distribuiti e in scenari di cloud computing.

Le sfide di questo modello risiedono nella complessità della comunicazione e della sincronizzazione tra le componenti distribuite, nonché in latenze inevitabilmente più elevate nella comunicazione di rete.


[^fn1]: https://www.minix3.org/
[^fn2]: https://www.gnu.org/software/hurd/

:::quiz{src="01-10-mikrokerne.quiz.json"}:::