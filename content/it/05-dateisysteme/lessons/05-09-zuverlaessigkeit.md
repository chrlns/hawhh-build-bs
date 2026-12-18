---
title: Affidabilità dei file system
chapter: 05-dateisysteme
lesson: 05-09-zuverlaessigkeit
order: 9
machine_translated: true
---
L'affidabilità dei file system è un aspetto importante, poiché perdite o corruzioni dei dati possono avere conseguenze gravi per utenti e applicazioni. In particolare, arresti anomali del sistema o interruzioni di corrente inattesi possono portare a incoerenze nel file system, se i dati nella cache non sono ancora stati scritti sul supporto. Per affrontare queste sfide sono stati sviluppati diversi meccanismi per il controllo e il ripristino della coerenza.

### Controllo e ripristino della coerenza

L'idea di base del controllo della coerenza consiste nel confrontare lo stato attuale del file system con lo stato coerente atteso e, in caso di deviazioni, intervenire correggendo. Ciò avviene tipicamente tramite strumenti speciali adaptati alla rispettiva struttura del file system. Esempi sono `scandisk` per i file system FAT, `chkdsk` per NTFS e `fsck` per i sistemi basati su Unix.

Questi strumenti eseguono una serie di verifiche per rilevare e correggere vari tipi di incoerenze. Tra i problemi più frequenti vi sono:

- Blocchi perduti, che non sono contrassegnati né come occupati né come liberi
- Blocchi occupati doppiamente, che erroneamente risultano assegnati a più file
- Incoerenze nelle strutture delle directory
- Attributi di file o metadati difettosi

Alcuni strumenti verificano anche i blocchi di dati, calcolando somma di controllo e confrontandole con le somma di controllo memorizzate nei metadati. Questo ha senz'altro senso, poiché i dischi nei dischi fissi meccanici sviluppano nel tempo difetti di superficie. Questi difetti fanno sì che singoli blocchi del disco non possano più essere letti. Poiché i dati utili (cioè i blocchi di dati) hanno una quota molto maggiore dei dati complessivi rispetto ai metadati del file system, è più probabile che questi errori si verifichino prima nei dati utili, i quali nel controllo di coerenza sopra descritto non verrebbero rilevati.

Anche i Solid State Disks (SSD) invecchiano con il tempo, per cui i blocchi di dati diventano col tempo sempre più difficili da leggere. I file system attuali come ZFS o btrfs memorizzano quindi in linea di principio somma di controllo per tutti i blocchi di dati, così che questi errori vengano almeno riconosciuti (sebbene non ancora corretti).

:::quiz{src="05-09-zuverlaessigkeit.quiz.json"}:::