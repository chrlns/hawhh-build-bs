---
title: Controllo degli accessi e gestione delle risorse
chapter: 07-sicherheitsaspekte
lesson: 07-03-zugriffskontrolle
order: 3
machine_translated: true
---
Il controllo efficace dell'accesso alle risorse e la loro gestione sono aspetti fondamentali della sicurezza dei sistemi operativi. In questa sezione vengono trattati tre concetti centrali: domini di protezione, liste di controllo degli accessi e capability. Questi meccanismi costituiscono la base per l'implementazione delle linee guida sulla sicurezza nei sistemi operativi moderni.

### Domini di protezione

I domini di protezione rappresentano un concetto per strutturare e controllare i diritti di accesso nei sistemi operativi. Un dominio può essere definito come un insieme di coppie (oggetto, diritti), dove ogni coppia specifica un oggetto particolare e un sottoinsieme di operazioni che possono essere eseguite su tale oggetto.

In pratica si crea spesso un dominio di protezione proprio per ogni utente, che stabilisce quali azioni tale utente può eseguire. Una caratteristica essenziale dei domini di protezione è che un processo viene sempre eseguito all'interno di un determinato dominio di protezione. Questo consente un controllo granulare dei diritti di accesso a livello di sistema.

Un esempio chiaro di implementazione dei domini di protezione si trova nei sistemi basati su UNIX (inclusi Linux). Qui un dominio viene definito dalla combinazione di User ID (UID) e Group ID (GID). Durante il processo di login questi ID vengono assegnati all'utente o alla shell dell'utente. I processi ereditano questi valori, che vengono poi utilizzati per la verifica dei diritti di accesso.

L'uso dei domini di protezione consente ai sistemi operativi di applicare il principio dei minimi privilegi (Principle of Least Privilege). Questo principio stabilisce che ogni processo dovrebbe essere dotato solo dei diritti minimi necessari per portare a termine i propri compiti. In questo modo l'eventuale entità del danno nel caso di una compromissione viene ridotta notevolmente.

### Liste di controllo degli accessi (Access Control Lists)

Le liste di controllo degli accessi (ACL) rappresentano un meccanismo flessibile per l'implementazione di controlli degli accessi ad alta granularità. Con questo approccio viene mantenuta una lista per ogni oggetto da proteggere, che stabilisce quali soggetti (processi o utenti che accedono) hanno quali diritti sull'oggetto.

Un vantaggio importante delle ACL risiede nella loro flessibilità. Esse permettono la definizione di diritti di accesso molto specifici, che possono andare oltre i classici diritti di lettura, scrittura ed esecuzione (RWX). Questo consente un adattamento preciso dei diritti di accesso ai requisiti di sistemi e applicazioni complessi.

Inoltre, le ACL sostengono il concetto di controllo degli accessi basato sui ruoli (Role-Based Access Control, RBAC). In questo caso i diritti di accesso possono essere assegnati non solo ai singoli utenti, ma anche a gruppi o ruoli. Ciò semplifica notevolmente la gestione dei diritti di accesso nelle grandi organizzazioni, poiché agli utenti possono semplicemente essere assegnati dei ruoli, invece di dover definire diritti individuali per ogni utente e per ogni oggetto.

*[in lavorazione]*

Nonostante la loro flessibilità, le ACL presentano anche degli svantaggi. La gestione delle ACL può diventare complessa con un gran numero di oggetti e utenti. Inoltre, la verifica dei diritti di accesso con ACL estese può causare una perdita di prestazioni, poiché per ogni accesso la lista corrispondente deve essere esplorata.