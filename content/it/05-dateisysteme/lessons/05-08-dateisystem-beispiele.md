---
title: Esempi di file system
chapter: 05-dateisysteme
lesson: 05-08-dateisystem-beispiele
order: 8
machine_translated: true
---
Lo sviluppo dei file system ha portato nel corso del tempo a diverse implementazioni, ciascuna con specifici vantaggi e svantaggi. Due esempi che hanno gettato le basi dei file system moderni sono il file system UNIX-V7 e il file system Linux ext2.

### File system UNIX-V7

Il file system UNIX-V7, introdotto nel 1979, definì principi fondamentali che ancora oggi trovano applicazione in molti file system moderni. Si distingue per le seguenti caratteristiche principali:

- File orientati ai byte (stream), gestiti tramite I-Nodes
- Struttura a partizione con blocco di boot, superblock, tabella delle I-Nodes e area dei blocchi di dati
- Impiego degli I-Nodes per la memorizzazione delle informazioni sui file

Un concetto centrale del file system UNIX-V7 è l'uso degli I-Nodes. Ogni I-Node contiene gli attributi di un file nonché puntatori ai relativi blocchi di dati. Per i file piccoli, i primi m blocchi del disco (tipicamente 10 o 12) vengono referenziati direttamente nell'I-Node. Per i file più grandi si ricorre a blocchi indiretti, che riferiscono a ulteriori tabelle di puntatori e rendono così possibile la gestione di file più estesi.

*[in lavorazione]*

Una proprietà notevole del file system UNIX-V7 è la possibilità di montare («mount») ogni partizione (ogni file system) in un punto qualsiasi della gerarchia delle directory. Ciò consente un'organizzazione flessibile del file system complessivo su più supporti fisici.

La ricerca di un file, ad esempio `/usr/ast/mbox`, avviene gradualmente attraverso la traversata della struttura delle directory, dove ogni passaggio richiede un accesso a un I-Node e potenzialmente più accessi ai blocchi di dati.

### File system Linux ext2

Il Second Extended Filesystem (ext2) è stato sviluppato come successore dell'Extended Filesystem (ext) per Linux e ha rappresentato a lungo il file system standard per molte distribuzioni Linux. Si basa sui principi del file system UNIX-V7, ma introduce miglioramenti per aumentare la scalabilità e per supportare file system e file di dimensioni maggiori.

Ext2 organizza il supporto in gruppi di blocchi, il che agevola la gestione dei file system grandi e migliora le prestazioni, poiché dati e metadati correlati vengono memorizzati più vicini tra loro.

*[in lavorazione]*

Ogni gruppo di blocchi contiene una copia del superblock e dei descriptor di gruppo, seguiti dal bitmap dei blocchi, dal bitmap delle I-Nodes, dalla tabella delle I-Nodes e dai blocchi di dati.

Ext2 amplifica il concetto di I-Node introducendo campi aggiuntivi per attributi estesi e liste di controllo degli accessi (ACL). Ciò consente un controllo più fine dei diritti di accesso ai file e supporta i moderni requisiti di sicurezza.

Un altro vantaggio di ext2 è la sua robustezza rispetto agli arresti anomali del sistema. Sebbene non implementi il journaling (introdotto solo con il successore ext3), offre strumenti come `e2fsck` per la verifica e la riparazione del file system dopo guasti di sistema inattesi.

### Zettabyte File System (ZFS)

*[in lavorazione]*