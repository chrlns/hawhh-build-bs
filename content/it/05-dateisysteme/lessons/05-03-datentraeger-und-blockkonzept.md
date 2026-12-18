---
title: Supporti e concetto di blocco
chapter: 05-dateisysteme
lesson: 05-03-datentraeger-und-blockkonzept
order: 3
machine_translated: true
---
### Supporti e concetto di blocco

I file system vengono implementati su supporti fisici come dischi fissi, SSD, chiavette USB o schede di memoria. Questi supporti mettono di norma a disposizione un'area di memoria lineare, suddivisa in blocchi. Un blocco ( talvolta chiamato anche settore) è la più piccola unità indirizzabile e ha tipicamente una dimensione di 512 byte o 4 kilobyte. L'indirizzamento avviene in modo lineare tramite numeri di blocco.

Anche i file system utilizzano spesso come unità organizzativa più piccola blocchi che corrispondono a uno o a un multiplo di un blocco fisico sul supporto. Questi blocchi vengono anch'essi chiamati blocchi *logici*.

La scelta della dimensione del blocco logico è un aspetto importante nell'implementazione di un file system. Una dimensione del blocco troppo grande può portare a uno spreco di spazio nei piccoli file, mentre una dimensione troppo piccola comporta un elevato impegno di gestione, in particolare per i file grandi. Le dimensioni tipiche dei blocchi vanno da 1 KiB (UNIX classico) fino a 64 KiB (MS-DOS/Windows), dove 4 KiB rappresenta una dimensione standard di uso comune.

Per organizzare i file in modo efficiente sui supporti, i file system utilizzano diversi metodi di allocazione. Tra questi vi sono l'allocazione contigua, l'allocazione mediante lista concatenata e l'impiego di tabelle di allocazione dei file (FAT) o I-Nodes. Questi metodi permettono al sistema operativo di mappare la struttura logica di file e directory sulla struttura fisica dei blocchi del supporto.

L'implementazione di un file system comprende anche strutture speciali come il Master Boot Record (MBR), le partizioni e il superblock. Il MBR contiene informazioni importanti sull'avvio (boot) del sistema e sulla partizione del supporto. Ogni partizione può ospitare un proprio file system, il che consente flessibilità nell'organizzazione dei dati. Il superblock di un file system contiene informazioni critiche sulla sua struttura e sulle sue proprietà. Spesso i file system memorizzano copie del superblock in varie parti del file system stesso, per poter ricostruire di nuovo il file system in caso di difetti hardware come errori di superficie dei dischi fissi.

:::quiz{src="05-03-datentraeger-und-blockkonzept.quiz.json"}:::