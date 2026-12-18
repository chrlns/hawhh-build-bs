---
title: Macchine virtuali
chapter: 01-einfuehrung
lesson: 01-11-virtuelle-maschinen
order: 11
machine_translated: true
---
### Macchine virtuali

Le macchine virtuali offrono un livello di astrazione sopra l'hardware fisico e rendono possibile l'esecuzione simultanea di più sistemi operativi su un host fisico. Un hypervisor (o Virtual Machine Monitor) gestisce l'assegnazione delle risorse tra le diverse macchine virtuali.

Questo approccio offre vantaggi considerevoli per quanto riguarda l'isolamento e l'uso delle risorse. Diversi sistemi operativi possono funzionare fianco a fianco sulla stessa hardware, senza influenziarsi a vicenda. Ciò è particolarmente utile negli ambienti server, dove rende possibile un consolidamento efficiente delle risorse.

Le sfide delle macchine virtuali risiedono nell'overhead dovuto al livello di astrazione aggiuntivo e nella complessa gestione delle risorse e nella pianificazione (scheduling) da parte dell'hypervisor. Tratteremo il tema della virtualizzazione nel [Capitolo 8: Virtualizzazione](../../pages/08-virtualisierung/08-01-vorteile.html).

### Approcci ibridi

Nella pratica, molti sistemi operativi moderni utilizzano approcci ibridi, che combinano caratteristiche di diverse strutture. Il kernel Linux, ad esempio, sebbene originariamente concepito come monolitico, ha assunto attraverso l'introduzione dei moduli kernel caricabili alcune caratteristiche di un sistema modulare.

Windows NT e macOS (Darwin) sono ulteriori esempi di kernel ibridi, che cercano di sfruttare i vantaggi di diversi approcci. Essi combinano un piccolo kernel con servizi aggiuntivi, che funzionano in parte in modalità kernel e in parte in modalità utente.

Questi approcci ibridi aspirano a un compromesso tra prestazioni, flessibilità e manutenibilità. Essi permettono di sfruttare i vantaggi delle diverse strutture e al tempo stesso di minimizzarne i rispettivi svantaggi.

La scelta della struttura del sistema operativo dipende da vari fattori, tra cui la piattaforma di destinazione, i requisiti di prestazione e la flessibilità desiderata. Ogni approccio ha i suoi specifici punti di forza e punti di debolezza.

Un sistema operativo per un sistema informatico definito in modo fisso, ad es. un design embedded, forse con scarse risorse, viene gestito con un kernel monolitico definito in modo fisso forse in modo più sensato che con un microkernel flessibile, ma più complesso.

:::quiz{src="01-11-virtuelle-maschinen.quiz.json"}:::