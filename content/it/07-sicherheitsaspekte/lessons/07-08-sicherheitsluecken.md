---
title: Sfruttamento delle vulnerabilità
chapter: 07-sicherheitsaspekte
lesson: 07-08-sicherheitsluecken
order: 8
machine_translated: true
---
Lo sfruttamento delle vulnerabilità nei sistemi operativi e nelle applicazioni rappresenta una seria minaccia per l'integrità e la sicurezza dei sistemi informatici. In questa sezione vengono discusse diverse tecniche per lo sfruttamento di punti deboli, nonché le contromisure implementate nei sistemi operativi moderni.

### Attacchi con buffer overflow

Gli attacchi con buffer overflow appartengono alle tecniche classiche per sfruttare le vulnerabilità nei sistemi software. Con questo tipo di attacco viene scritta in un buffer una quantità di dati maggiore di quella che esso può contenere, con la conseguenza che vengono sovrascritte aree di memoria adiacenti. Ciò può portare a una manipolazione del flusso di controllo del programma da parte dell'attaccante, che così fa eseguire il proprio codice.

Un esempio tipico di buffer overflow è l'uso di funzioni non sicure come `strcpy` in C, che non effettuano alcun controllo della dimensione del buffer. Sovrascrivendo in modo mirato il puntatore di ritorno sullo stack, un attaccante può dirottare l'esecuzione del programma verso un indirizzo qualsiasi, tipicamente verso codice malevolo introdotto di nascosto.

### Protezione dall'esecuzione dei dati e return-to-libc

In reazione agli attacchi con buffer overflow è stata introdotta la protezione dall'esecuzione dei dati (Data Execution Prevention, DEP). Le CPU moderne la supportano tramite il bit NX (No-eXecute), che impedisce l'esecuzione di dati nei segmenti non di codice. Ciò rende più difficile per gli attaccanti eseguire direttamente codice introdotto di nascosto.

In risposta a questa misura di protezione, gli attaccanti hanno sviluppato la tecnica «return-to-libc». Invece di introdurre di nascosto il proprio codice, il ritorno viene manipolato in modo che punti a una funzione di libreria già presente in memoria. Un obiettivo frequente è la funzione `system()` nella libreria standard C, che consente di eseguire arbitrari comandi della shell.

### Attacchi di code reuse

Gli attacchi di code reuse, come il Return-Oriented Programming (ROP), rappresentano un'evoluzione dell'approccio return-to-libc. Con questa tecnica l'attaccante cerca brevi sequenze di codice (i cosiddetti *gadget*) nel codice del programma esistente, che terminano con un'istruzione di ritorno. Concatenando abilmente questi gadget si può generare un comportamento complesso, senza introdurre di nascosto il proprio codice.

Questo tipo di attacco è particolarmente efficace contro i sistemi con protezione dall'esecuzione dei dati attiva, poiché viene utilizzato solo codice già esistente ed eseguibile.

### Address Space Layout Randomization (ASLR)

Per rendere più difficili gli attacchi di code reuse è stata introdotta l'Address Space Layout Randomization (ASLR). L'ASLR randomizza gli indirizzi di memoria dei segmenti di programma e delle librerie a ogni avvio del programma. Ciò rende più difficile per gli attaccanti prevedere gli indirizzi esatti di funzioni o gadget.

Sebbene l'ASLR migliori notevolmente la sicurezza, essa non è invalicabile. Gli attaccanti hanno sviluppato tecniche per aggirare l'ASLR, per esempio sfruttando fughe di memoria (memory leak) o attraverso attacchi ripetuti, che si basano su probabilità statistiche.

### Attacchi senza modifica del flusso di controllo

Non tutti gli attacchi mirano a modificare il flusso di controllo di un programma. Alcuni attacchi manipolano invece valori dei dati, per influire sul comportamento del programma o per estrarre informazioni sensibili. Questo tipo di attacchi, spesso definiti «Data-Only Attacks», è particolarmente difficile da rilevare e da prevenire, poiché non causano anomalie evidenti nell'esecuzione del programma.

:::quiz{src="07-08-sicherheitsluecken.quiz.json"}:::