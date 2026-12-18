---
title: Pipes
chapter: 03-synchronisation
lesson: 03-14-pipes
order: 14
machine_translated: true
---
### Pipes

Pipes zijn een klassiek UNIX-mechanisme voor inter-procescommunicatie dat een unidirectionele gegevensstroom tussen processen mogelijk maakt. Ze functioneren naar het FIFO-principe (First In, First Out) en bieden een eenvoudige maar effectieve methode voor de gegevensuitwisseling.

Pipes hebben een vaste capaciteit (interne buffer), minimaal 512 bytes (volgens de POSIX-norm), typischerwijze een veelvoud van de paginagrootte. Linux gebruikt standaard 16 pagina's als buffer (zie `PIPE_DEF_BUFFERS` in `include/linux/pipe_fs_i.h`), dus afhankelijk van de paginagrootte bijvoorbeeld 64 KiB. De grootte kan met de functie `fcntl` worden opgevraagd en gewijzigd.

Ze ondersteunen blokkerende operaties voor lezen en schrijven. UNIX waarborgt daarbij de wederzijdse uitsluiting bij de toegang tot pipes.

Er zijn twee soorten pipes in UNIX:

1. Onbenoemde pipes: deze kunnen alleen tussen verwante processen gebruikt worden en worden aangemaakt met de «pipe»-systeemoproep.
2. Benoemde pipes (FIFO's): deze staan de communicatie tussen niet-verwante processen toe en zijn zichtbaar in het bestandssysteem.

De werking van pipes kan als volgt beschreven worden:

- Een schrijvend proces wordt onmiddellijk uitgevoerd indien er nog voldoende plaats in de pipe is. Anders wordt het geblokkeerd.
- Een lezend proces wordt geblokkeerd wanneer het meer bytes wil lezen dan er momenteel in de pipe aanwezig zijn.

Pipes zijn bijzonder nuttig voor de implementatie van pipelines in shell-scripts en voor eenvoudige vormen van inter-procescommunicatie in UNIX-systemen.

**Pipes in Java**

In Java worden pipes geïmplementeerd door de klassen `PipedInputStream` en `PipedOutputStream`. Deze bieden een eenvoudige mogelijkheid voor de unidirectionele communicatie tussen threads binnen hetzelfde proces.

Voorbeeld voor het gebruik van pipes in Java:

```java
PipedOutputStream pout = new PipedOutputStream();
PipedInputStream pin = new PipedInputStream(pout);

// Schreiben in die Pipe
pout.write(data);

// Lesen aus der Pipe
int byteData = pin.read();
```

Pipes in Java zijn blokkerend: `write()` blokkeert wanneer de pipe vol is, en `read()` blokkeert wanneer de pipe leeg is. Dit komt overeen met het gedrag van een beperkte buffer in het producent-consumentprobleem.

Message passing, in het bijzonder in de vorm van pipes, biedt een flexibele en efficiënte mogelijkheid voor de inter-procescommunicatie, die zowel in lokale als in verdeelde systemen ingezet kan worden.

:::quiz{src="03-14-pipes.quiz.json"}:::