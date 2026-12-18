---
title: File utilizzati in comune
chapter: 05-dateisysteme
lesson: 05-06-geteilte-dateien
order: 6
machine_translated: true
---
L'utilizzo condiviso di file da parte di più utenti o processi è un aspetto importante della funzionalità dei file system. Ciò è reso possibile da diversi meccanismi come gli *Hard Links* e i *Soft Links*, nonché dai file system virtuali.

### Hard Links e Soft Links

I link sono un concetto nei file system basati su Unix che consente di accedere a un file con nomi diversi o da luoghi diversi del file system. Esistono due tipi principali di link: Hard Links e Soft Links (noti anche come link simbolici).

Gli Hard Links rappresentano riferimenti diretti ai dati fisici di un file. Tecnicamente parlando, un Hard Link è una voce di directory aggiuntiva che punta allo stesso I-Node del file originale. Ciò significa che più nomi di file possono effettivamente rappresentare lo stesso file. Gli Hard Links hanno alcune proprietà importanti:

- Possono essere creati solo all'interno dello stesso file system.
- Il file originale permane fintantoché almeno un Hard Link lo riferisce.
- Le modifiche al file effettuate tramite un Hard Link sono immediatamente visibili a tutti gli altri Hard Link.
- Gli Hard Links non possono riferire a directory.

I Soft Links, invece, sono file autonomi che contengono semplicemente il percorso verso un altro file o una directory. Nel loro funzionamento ricordano i collegamenti nei sistemi Windows. I Soft Links offrono maggiore flessibilità:

- Possono essere creati oltre i confini del file system.
- Possono riferire a directory.
- Se il file di destinazione viene eliminato, il Soft Link diventa non valido («dangling link»).

La creazione dei link avviene nei sistemi Unix tramite il comando `ln`. Un Hard Link viene creato con `ln datei1 linkdateiname1`, mentre un Soft Link viene generato con `ln -s datei1 linkdateiname1`.

L'uso dei link offre diversi vantaggi:

- Uso efficiente della memoria, poiché sono possibili più riferimenti agli stessi dati.
- Flessibilità nell'organizzazione di file e directory.
- Possibilità di rendere i file disponibili in più punti del file system senza duplicarli.

:::quiz{src="05-06-geteilte-dateien.quiz.json"}:::