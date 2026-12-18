---
title: Tipi di attaccanti e le loro motivazioni
chapter: 07-sicherheitsaspekte
lesson: 07-02-angreifertypen-und-ihre-motive
order: 2
machine_translated: true
---
### Tipi di attaccanti e le loro motivazioni

La varietà dei potenziali attaccanti e delle loro motivazioni rappresenta una sfida particolare per la sicurezza dei sistemi operativi. Tra i possibili attaccanti si contano:

- Soggetti criminali
- Organizzazioni governative (ad es. esercito o servizi segreti)
- Aziende
- Hacker (nel senso dell'etica hacker)

Interessi finanziari spingono spesso i soggetti criminali e, in alcuni casi, anche le aziende. Interessi strategici sono spesso al centro delle attività di organizzazioni governative e di aziende concorrenti. Gli hacker nel senso tradizionale dell'etica hacker possono essere motivati da sfide intellettuali o dal desiderio di scoprire vulnerabilità.

### Sfide nella costruzione di sistemi sicuri

Lo sviluppo di veri sistemi informatici sicuri rappresenta un'enorme sfida. In teoria è possibile verificare la correttezza dei sistemi software, ma in pratica ciò si rivela estremamente oneroso e spesso non realizzabile.

La complessità dei sistemi informatici moderni porta a un comportamento non deterministico, il che rende difficile prevedere e controllare tutti i possibili stati del sistema. Inoltre, le retrocompatibilità richiedono spesso di mantenere componenti più vecchi e forse meno sicuri. L'enorme sforzo necessario per una verifica completa supera nella maggior parte dei casi le risorse disponibili.

Come approccio alla soluzione di queste sfide si è affermato il concetto di Trusted Computing Base (TCB). Questo concetto mira a ridurre al minimo la parte critica per la sicurezza di un sistema e a implementarla e verificarla con particolare cura.

### Concetto di Trusted Computing Base

La Trusted Computing Base comprende tutte le componenti di un sistema informatico che sono essenziali per la sua sicurezza. Essa include elementi sia hardware che software che insieme costituiscono la base per l'applicazione della politica di sicurezza del sistema.

L'obiettivo nell'implementazione di una TCB è mantenere l'entità delle componenti critiche per la sicurezza il più piccola possibile. Ciò facilita la verifica approfondita e la messa in sicurezza di queste componenti. La TCB comprende tipicamente il kernel del sistema operativo, parti della hardware rilevanti per la sicurezza (come ad esempio i meccanismi per la gestione della memoria) e servizi di sicurezza di base.

Un aspetto essenziale della TCB è che tutte le decisioni sulla sicurezza devono essere prese o applicate dalle sue componenti. Ogni parte del sistema esterna alla TCB viene considerata potenzialmente non sicura e non deve avere alcuna influenza sulle decisioni critiche per la sicurezza.

L'implementazione di una TCB efficace richiede una pianificazione e un progettazione accurate. Devono essere definite interfacce chiare tra la TCB e il resto del sistema, e l'integrità della TCB deve essere garantita in ogni momento. Nei sistemi moderni vengono spesso impiegati meccanismi di sicurezza basati su hardware come i Trusted Platform Module (TPM), per proteggere e verificare l'integrità della TCB.

:::quiz{src="07-02-angreifertypen-und-ihre-motive.quiz.json"}:::