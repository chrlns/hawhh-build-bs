---
title: Concetti dei sistemi operativi
chapter: 01-einfuehrung
lesson: 01-07-konzepte
order: 7
machine_translated: true
---
I sistemi operativi moderni si basano su una serie di concetti fondamentali, che si sono evoluti nel corso del tempo. Essi costituiscono la base dei complessi sistemi software che utilizziamo oggi. In questa sezione esamineremo più da vicino gli elementi più importanti di un sistema operativo e le loro funzioni.

### Componenti del sistema operativo

Un sistema operativo moderno è composto da diverse componenti che collaborano per gestire l'hardware e fornire un'interfaccia per i programmi applicativi. Le componenti principali comprendono il kernel, la shell, i driver e vari scheduler o manager.

Il **kernel** costituisce il cuore del sistema operativo e opera in modalità kernel privilegiata con accesso diretto all'hardware. Esso è responsabile di compiti fondamentali come la gestione dei processi, la gestione della memoria e il coordinamento delle operazioni di input/output. Il kernel assicura che le diverse parti del sistema collaborino senza interruzioni e che le risorse vengano utilizzate in modo efficiente.

:::info{title="Modalità kernel e modalità utente"}
Il passaggio tra modalità kernel e modalità utente è compito del kernel. In modalità kernel il codice eseguito ha in principio accesso completo all'hardware e può influire su tutti gli aspetti dell'esecuzione dei programmi e della gestione della memoria. È facilmente comprensibile che questa modalità non è pensata per l'esecuzione di programmi applicativi. Per questo serve la modalità utente.

Sulle CPU x86 (e anche su altre architetture) sono disponibili diversi livelli di protezione dal Ring 0 (il più privilegiato) al Ring 3 (il meno privilegiato). Teoricamente il sistema operativo potrebbe utilizzare questi quattro livelli per definire classi di protezione diverse per i processi. nella pratica tutti i sistemi operativi moderni utilizzano solo il Ring 0 (per il kernel) e il Ring 3 (per i programmi applicativi). Il passaggio tra questi livelli costa un po' di calcolo durante l'esercizio.
:::

La **shell** serve come interfaccia utente e può essere grafica (GUI) oppure basata su riga (interprete di comandi a riga, console, si veda la figura fish-shell). Essa riceve i comandi dell'utente, li interpreta e avvia o arresta i processi di conseguenza. La shell gioca un ruolo decisivo nell'interazione tra utente e sistema e offre spesso strumenti per la gestione del sistema e l'automatizzazione dei compiti.

:::image{src="images/fish-shell" alt="Una shell testuale" caption="Una shell testuale"}:::

I **driver** sono componenti software speciali che rendono possibile la comunicazione tra il sistema operativo e hardware specifico. Essi astraggono la complessità delle interfacce hardware e mettono a disposizione del sistema operativo un'interfaccia uniforme. Se il produttore dell'hardware fornisce il driver, il sistema operativo non deve occuparsi dei singoli dettagli dell'hardware specifico, ma può utilizzare un'interfaccia comune, ad es. USB o PCI.

Gli **scheduler** e i vari **manager** sono responsabili dell'assegnazione e della gestione efficiente delle risorse di sistema come tempo CPU, memoria principale e dispositivi di input/output. Essi giocano un ruolo decisivo nel garantire le prestazioni e la stabilità del sistema.

:::quiz{src="01-07-konzepte.quiz.json"}:::