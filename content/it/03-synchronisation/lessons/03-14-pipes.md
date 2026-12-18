---
title: Pipe
chapter: 03-synchronisation
lesson: 03-14-pipes
order: 14
machine_translated: true
---
### Pipe

Le pipe sono un classico meccanismo UNIX per la comunicazione tra processi, che consente un flusso di dati unidirezionale tra processi. Esse funzionano secondo il principio FIFO (First In, First Out) e offrono un metodo semplice ma efficace per lo scambio di dati.

Le pipe hanno una capacità fissa (buffer interno), di almeno 512 byte (secondo lo standard POSIX), tipicamente un multiplo della dimensione della pagina. Linux utilizza per impostazione predefinita 16 pagine come buffer (vedi `PIPE_DEF_BUFFERS` in `include/linux/pipe_fs_i.h`), quindi a seconda della dimensione della pagina, ad es. 64 KiB. La dimensione può essere interrogata e modificata con la funzione `fcntl`.

Esse supportano operazioni bloccanti per la lettura e la scrittura. UNIX garantisce in tal modo la mutua esclusione nell'accesso alle pipe.

Esistono due tipi di pipe in UNIX:

1. Pipe non nominate: queste possono essere utilizzate solo tra processi parenti e vengono create con la chiamata di sistema «pipe».
2. Pipe nominate (FIFO): queste consentono la comunicazione tra processi non parenti e sono visibili nel file system.

Il funzionamento delle pipe può essere descritto come segue:

- Un processo che scrive viene eseguito immediatamente se nella pipe è ancora presente spazio sufficiente. Altrimenti viene bloccato.
- Un processo che legge viene bloccato se vuole leggere più byte di quelli attualmente presenti nella pipe.

Le pipe sono particolarmente utili per l'implementazione di pipeline negli script shell e per forme semplici di comunicazione tra processi nei sistemi UNIX.

**Pipe in Java**

In Java le pipe sono implementate tramite le classi `PipedInputStream` e `PipedOutputStream`. Queste offrono un modo semplice per la comunicazione unidirezionale tra thread all'interno dello stesso processo.

Esempio per l'uso delle pipe in Java:

```java
PipedOutputStream pout = new PipedOutputStream();
PipedInputStream pin = new PipedInputStream(pout);

// Schreiben in die Pipe
pout.write(data);

// Lesen aus der Pipe
int byteData = pin.read();
```

Le pipe in Java sono bloccanti: `write()` si blocca quando la pipe è piena e `read()` si blocca quando la pipe è vuota. Ciò corrisponde al comportamento di un buffer limitato nel problema produttore-consumatore.

Il message passing, in particolare nella forma delle pipe, offre un modo flessibile ed efficiente per la comunicazione tra processi, che può essere utilizzato sia in sistemi locali sia in sistemi distribuiti.

:::quiz{src="03-14-pipes.quiz.json"}:::