---
title: Minacce e fondamenti della sicurezza dei sistemi operativi
chapter: 07-sicherheitsaspekte
lesson: 07-01-bedrohungen-grundlagen
order: 1
machine_translated: true
---
## Panoramica

Nel mondo connesso e digitalizzato di oggi, gli aspetti della sicurezza dei sistemi operativi rivestono un ruolo centrale. Essi costituiscono il fondamento per la protezione dei dati, l'integrità dei sistemi e la disponibilità dei servizi. Questo capitolo si occupa della tematica della sicurezza dei sistemi operativi.

Cominciamo con una panoramica del panorama delle minacce e della motivazione dei vari tipi di attaccanti. Questa analisi ci porta alla domanda fondamentale se sia possibile costruire sistemi completamente sicuri. In questo contesto viene introdotto il concetto di Trusted Computing Base.

Un aspetto centrale del capitolo riguarda i meccanismi per il controllo degli accessi e la gestione delle risorse. Esaminiamo i concetti dei domini di protezione, delle liste di controllo degli accessi e delle capability, che permettono ai sistemi operativi di controllare e monitorare con precisione l'accesso alle risorse critiche.

L'autenticazione degli utenti rappresenta un'altra componente della sicurezza del sistema. Analizziamo diversi metodi di autenticazione, dai classici metodi a password a tecniche come le password usa e getta e i procedimenti challenge-response, fino ad approcci biometrici e standard moderni come WebAuthn.

Infine ci dedichiamo all'esame di vulnerabilità specifiche e tecniche di attacco. Consideriamo attacchi con buffer overflow, attacchi di code reuse e metodi più subtili come gli attacchi di format string. A tal proposito discutiamo anche contromisure come la protezione dall'esecuzione dei dati (DEP) e l'Address Space Layout Randomization, che vengono implementate dai sistemi operativi moderni per rendere tali attacchi più difficili.

La sicurezza dei sistemi operativi è di grande importanza per l'integrità e l'affidabilità dei moderni sistemi IT. I sistemi operativi costituiscono la base per tutte le applicazioni e i servizi che vi si basano, per cui la loro sicurezza gioca un ruolo centrale nella sicurezza complessiva di un sistema. La motivazione a occuparsi in modo intensivo della sicurezza dei sistemi operativi deriva dalle molteplici minacce a cui i sistemi IT sono esposti.

Queste minacce possono essere suddivise in tre categorie principali, che corrispondono direttamente agli obiettivi fondamentali di protezione della sicurezza IT: riservatezza, integrità e disponibilità. Il rischio di divulgazione di dati riservati minaccia la riservatezza, mentre la possibilità di manipolazione dei dati mette in pericolo l'integrità. Gli attacchi che mirano a un rifiuto di servizio (Denial of Service) minacciano la disponibilità di sistemi e servizi.

Per fronteggiare efficacemente queste minacce è essenziale implementare meccanismi di protezione robusti nei sistemi operativi. Questi meccanismi devono essere in grado di controllare con precisione l'accesso alle risorse e di garantire un'autenticazione affidabile degli utenti. Inoltre è di grande importanza evitare gli errori software tipici, che possono portare a vulnerabilità e punti deboli nel software a basso livello di sistema.

:::quiz{src="07-01-bedrohungen-grundlagen.quiz.json"}:::