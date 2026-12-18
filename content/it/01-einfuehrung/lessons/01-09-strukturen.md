---
title: Strutture dei sistemi operativi
chapter: 01-einfuehrung
lesson: 01-09-strukturen
order: 9
machine_translated: true
---
La struttura di un sistema operativo determina in misura determinante la sua capacità operativa, la sua flessibilità, la sua sicurezza e la sua manutenibilità. Nel corso dello sviluppo dei sistemi operativi si sono formati diversi approcci, ciascuno con vantaggi e svantaggi specifici. In questa sezione esamineremo le principali strutture dei sistemi operativi e confronteremo le loro caratteristiche.

### Sistemi monolitici

I sistemi monolitici rappresentano l'approccio tradizionale dell'architettura dei sistemi operativi. In questa struttura l'intero sistema operativo viene eseguito come «un programma» in modalità kernel. Tutte le funzioni del sistema operativo sono strettamente intrecciate tra loro e condividono uno spazio di indirizzamento comune. Ciò porta a una comunicazione molto efficiente tra le diverse parti del sistema, poiché le chiamate di funzione possono avvenire direttamente e senza overhead. Tecnicamente tutte le parti del kernel sono linkate in un unico programma.

Le prime versioni di Unix e il kernel Linux (sebbene il kernel Linux moderno possa essere considerato un kernel ibrido) sono esempi di sistemi monolitici. Il principale vantaggio di questa struttura risiede nella sua capacità operativa, poiché l'accesso diretto alle risorse hardware e l'integrazione stretta di tutte le componenti rendono possibile un'esecuzione rapida.

Tuttavia, questa struttura comporta anche svantaggi considerevoli. La complessità e le svariate dipendenze tra le funzioni rendono i sistemi monolitici difficili da manutenere e da estendere. Un errore in una parte del sistema può potenzialmente far bloccare l'intero sistema, il che compromette la stabilità e l'affidabilità.

:::quiz{src="01-09-strukturen.quiz.json"}:::