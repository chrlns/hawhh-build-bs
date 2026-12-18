---
title: Capability
chapter: 07-sicherheitsaspekte
lesson: 07-04-capabilities
order: 4
machine_translated: true
---
### Capability

Le capability rappresentano un approccio alternativo al controllo degli accessi, diverso dalle ACL. Con questo concetto i diritti di accesso non vengono memorizzati per oggetto, ma per soggetto (processo o utente). Ogni processo dispone di una lista di capability, che definiscono le sue operazioni consentite su oggetti determinati.

Un vantaggio importante delle capability risiede nella loro efficienza in fase di esecuzione. Poiché un processo porta con sé direttamente i propri diritti di accesso, non è necessaria un' esplorazione onerosa delle ACL. Ciò può portare, in particolare nei sistemi con verifiche di accesso frequenti, a un miglioramento significativo delle prestazioni.

Inoltre, le capability sostengono molto bene il principio di incapsulamento dei processi. Un processo può accedere solo agli oggetti per i cui capability possiede esplicitamente. Ciò facilita l'implementazione del principio dei minimi privilegi e può aumentare la sicurezza del sistema complessivo.

Tuttavia, l'approccio a capability comporta anche delle sfide. Un importante svantaggio è la difficoltà di revocare o modificare i diritti di accesso su un oggetto determinato. Poiché i diritti sono memorizzati in modo decentralizzato presso i processi, una tale modifica richiede potenzialmente l'esplorazione e l'aggiornamento di tutti i processi nel sistema.

Nonostante queste sfide, le capability trovano applicazione in vari sistemi operativi e architetture di sicurezza moderni, spesso in combinazione con altri meccanismi di controllo degli accessi. Esse offrono, in particolare nei sistemi distribuiti e nelle architetture a microkernel, interessanti possibilità per l'implementazione di un controllo degli accessi ad alta granularità.

La scelta tra ACL e capability – oppure una combinazione di entrambi gli approcci – dipende dai requisiti specifici e dalle caratteristiche del rispettivo sistema. I sistemi operativi moderni tendono a implementare framework flessibili che supportano diversi meccanismi di controllo degli accessi, consentendo così un adattamento optimale alle varie esigenze di sicurezza.

:::quiz{src="07-04-capabilities.quiz.json"}:::