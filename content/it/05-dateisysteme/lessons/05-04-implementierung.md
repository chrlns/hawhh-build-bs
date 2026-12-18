---
title: Implementazione di file system
chapter: 05-dateisysteme
lesson: 05-04-implementierung
order: 4
machine_translated: true
---
L'implementazione dei file system rappresenta un compito complesso, in cui la struttura logica di file e directory deve essere mappata sulla struttura fisica dei supporti. A tal fine devono essere considerati diversi aspetti come efficienza, affidabilità e flessibilità.

### Layout di un file system

Un tipico layout di file system è composto da diverse componenti disposte sul supporto in una determinata sequenza. Gli elementi essenziali comprendono:

- Blocco di boot (Master Boot Record): contiene il bootloader e le informazioni per l'avvio del sistema.
- Superblock: memorizza metadati critici sul file system, come la dimensione del blocco, il numero di blocchi e i riferimenti agli I-Nodes.
- Tabella delle I-Nodes: una raccolta di I-Nodes che contengono metadati sui singoli file.
- Blocchi di dati: l'area in cui vengono memorizzati i contenuti effettivi dei file.

Questa struttura può variare a seconda del file system specifico.

### Metodi di allocazione

Il modo in cui i file vengono organizzati sul supporto ha un influsso considerevole sulle prestazioni e sull'efficienza del file system. Esistono diversi metodi di allocazione, ciascuno con specifici vantaggi e svantaggi.

#### Allocazione contigua

Nell'allocazione contigua i blocchi di un file vengono memorizzati in un'area continua del supporto. Questo metodo offre accessi sequenziali veloci sui supporti meccanici, poiché i dati si trovano fisicamente accostati. Tuttavia sorgono problemi con la frammentazione e con la crescita dei file, poiché potrebbe non essere disponibile un'area contigua sufficientemente grande.

#### Lista concatenata

L'allocazione mediante lista concatenata utilizza puntatori per collegare tra loro i blocchi di un file. Ogni blocco contiene un riferimento al blocco successivo del file. Questo metodo è flessibile nell'assegnazione dello spazio, ma può portare a un peggioramento delle prestazioni negli accessi casuali, poiché è necessario scorrere l'intera catena.

#### File Allocation Table (FAT)

La File Allocation Table (FAT) è un ulteriore sviluppo della lista concatenata, in cui le informazioni di concatenazione vengono memorizzate in una tabella separata. La FAT contiene per ogni blocco del supporto una voce che oppure riferisce al blocco successivo di un file, oppure segna la fine del file. Questo metodo consente accessi più rapidi rispetto alla semplice lista concatenata, poiché le informazioni di concatenazione possono essere mantenute nella memoria principale.

#### I-Nodes

Il sistema di I-Nodes, utilizzato in molti file system basati su Unix, memorizza i metadati e i riferimenti ai blocchi in una struttura dati separata, l'I-Node. Un I-Node contiene informazioni come dimensione del file, diritti di accesso e timestamp, nonché riferimenti diretti e indiretti ai blocchi di dati del file. Questo sistema consente accessi efficienti a file di dimensioni diverse e supporta funzioni come i link fissi (hard link).

:::quiz{src="05-04-implementierung.quiz.json"}:::