---
title: Che cos'è un sistema operativo?
chapter: 01-einfuehrung
lesson: 01-01-was-ist-ein-betriebssystem
order: 1
machine_translated: true
---
## Panoramica

I sistemi operativi costituiscono il fondamento dei moderni sistemi informatici e rivestono così un ruolo centrale nella tecnologia dell'informazione. Funzionano come intermediari spesso invisibili, come interfaccia tra l'hardware di un computer e i programmi applicativi eseguiti su di esso. In questo capitolo introduttivo esploreremo i concetti, le funzioni e le strutture fondamentali dei sistemi operativi, in particolare dei kernel dei sistemi operativi.

Iniziamo esaminando la domanda *Che cos'è un sistema operativo?*, per sviluppare una comprensione dei compiti e dell'importanza di questo software complesso. Successivamente getteremo uno sguardo sulla davvero affascinante storia dei sistemi operativi, strettamente legata allo sviluppo della tecnologia informatica.

Conosceremo anche diverse strutture (o architetture) dei kernel dei sistemi operativi, dai sistemi monolitici ai microkernel.

Infine, in questo capitolo ci occuperemo delle basi di Linux, uno dei kernel di sistema operativo più importanti e diffusi del presente. Ciò non solo approfondirà la nostra comprensione dell'applicazione pratica dei concetti dei sistemi operativi, ma creerà anche una base per gli esercizi di laboratorio.

Nel prosieguo di questo documento ci occuperemo dei concetti fondamentali alla base di tutti i sistemi operativi moderni. Tra questi figurano temi come la gestione dei processi, la gestione della memoria, i file system, gli aspetti della sicurezza e la virtualizzazione.

:::info{title="Note sull'implementazione dei sistemi operativi"}
Questo documento non è una guida all'implementazione di un nuovo sistema operativo. Ciò nonostante è certamente interessante dare un'occhiata sotto il cofano dei sistemi operativi. Lo faremo nel corso del documento, in senso letterale all'interno di questi riquadri di testo, quando sarà tematizzabile in modo pertinente.
:::

:::try{title="Note sull'applicazione"}
Nel corso del documento, in un punto o nell'altro, ci sono cose pratiche che si possono provare direttamente. Le presenterò in questi riquadri di testo.

Quando vengono indicati comandi della shell, fate attenzione al primo carattere:
`# Dies ist ein Befehl, der root-Rechte erfordert` e
`$ dies ist ein Befehl, der nur normale Benutzerrechte erfordert`.
:::

Probabilmente ogni persona che ha utilizzato un dispositivo tecnico non banale ha già avuto contatti con un sistema operativo e forse anche un'idea di cosa sia. Motivo più che sufficiente per dare un'occhiata più da vicino a una definizione e alle aree di compito dei sistemi operativi.

### Definizione e compiti

Un sistema operativo è un software complesso che funge da interfaccia tra l'hardware di un computer e i programmi applicativi (Tanenbaum/Woodhull 2006, p. 4 e seguenti; Tanenbaum 1995, p. 5 e seguenti). La complessità non è una condizione necessaria per un sistema operativo, ma deriva dai compiti centrali che esso deve svolgere:

- Inizializzazione e gestione oppure organizzazione delle risorse hardware
- Fornitura di un'interfaccia uniforme per i programmi applicativi
- Coordinamento di processi (applicazioni) in esecuzione contemporanea
- Garanzia della sicurezza del sistema e della protezione dei dati

Il sistema operativo costituisce quindi il livello software fondamentale che consente l'esercizio di un computer e controlla l'esecuzione di applicazioni e compiti.

:::quiz{src="01-01-was-ist-ein-betriebssystem.quiz.json"}:::