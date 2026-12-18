---
title: Fondamenti
chapter: 05-dateisysteme
lesson: 05-01-grundlagen
order: 1
machine_translated: true
---
## Panoramica

I file system rappresentano l'interfaccia tra la concezione astratta dei dati nei programmi applicativi e la memorizzazione fisica su supporti. Essi permettono un'organizzazione, una memorizzazione e un accesso efficienti ai dati, nascondendo al contempo la complessità delle strutture hardware sottostanti all'utente e alle applicazioni.

In questo capitolo esamineremo in dettaglio i concetti fondamentali e le tecniche di implementazione dei file system. Cominceremo con un'analisi dei mattoni elementari — file e directory — e delle operazioni che su di essi possono essere eseguite. Successivamente ci dedicheremo ai diversi metodi per l'organizzazione dei dati sui supporti di memoria, inclusi i concetti di allocazione contigua, liste concatenate e strutture basate su indici come gli I-Nodes.

Un focus particolare è posto sull'implementazione di (semplici) file system, nei quali esamineremo principi e proprietà di base, ad esempio il layout dei file system tipici, l'importanza della dimensione del blocco e il ruolo del Master Boot Record e delle partizioni.

Per rendere concreti i concetti teorici, esamineremo in dettaglio due esempi specifici di file system: il storicamente importante file system UNIX-V7 e il file system Linux ext2, un po' più moderno (ma ormai anch'esso vecchio). Questi esempi ci aiuteranno a comprendere l'attuazione pratica dei principi discussi.

Infine ci occuperemo della questione dell'affidabilità dei file system. Esamineremo metodi per il controllo e il ripristino della coerenza, in particolare lo strumento fsck, e discuteremo di come i file system gestiscano le potenziali incoerenze che possono derivare da arresti anomali del sistema o da difetti hardware.

### File e directory

I file system costituiscono la base per la memorizzazione persistente dei dati nei moderni sistemi operativi. Essi organizzano le informazioni sotto forma di file, che possono essere considerati come unità logiche di dati. I file servono sia come sorgente di dati per le applicazioni sia come archiviazione a lungo termine dei dati applicativi. Per consentire una gestione efficiente, i file vengono organizzati in directory, che formano una struttura gerarchica.

Una directory, chiamata anche «Directory» o cartella, adempie a diverse funzioni importanti. Stabilisce una corrispondenza tra i nomi dei file e i file corrispondenti e contiene una lista di tutti i nomi dei file insieme alle relative informazioni di gestione. Tali informazioni comprendono tipicamente gli attributi dimensione, data di memorizzazione, stato, eventualmente tipo di file, nonché diritti di possesso e di accesso. Le directory stesse sono a loro volta file speciali che, nella maggior parte dei file system, fanno parte di una struttura ad albero gerarchica.

La denominazione dei file segue in genere uno schema in cui un nome di file consiste in un nome e un'estensione, anche se ciò non è strettamente necessario. Per un'identificazione più precisa del tipo di file si ricorre spesso ai MIME-Type. I file possono presentare tipi diversi, dove la forma più elementare è un flusso di byte.

Nei sistemi operativi UNIX sono inoltre diffuse le speciali file device, che permettono di rendere l'hardware disponibile in modalità utente: ad esempio, supporti come i dischi fissi sono accessibili anche come *un* file.Nel capitolo [Input/Output](../../pages/06-eingabeausgabe/06-01-io-hardware.html) questo aspetto viene trattato più in dettaglio.

:::quiz{src="05-01-grundlagen.quiz.json"}:::